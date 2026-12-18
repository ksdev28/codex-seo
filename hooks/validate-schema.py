#!/usr/bin/env python3
"""Post-edit JSON-LD schema validation hook for Antigravity.

Validates JSON-LD schema after write_file / edit_file tool executions using
Antigravity's PostToolUse protojson contract:
- On skipped/clean/errored tool calls, prints `{}` and exits 0.
- When critical issues or warnings are found, prints
  `{"overwriteResult": "..."}` and exits 0 so the agent immediately sees the
  validation feedback.
"""

import json
import os
import re
import sys
from typing import Any, List, Optional

BRACKET_PLACEHOLDERS = (
    "[Business Name]",
    "[City]",
    "[State]",
    "[Phone]",
    "[Address]",
    "[Your",
    "[INSERT",
    "[URL]",
    "[Email]",
)
BARE_PLACEHOLDER_RE = re.compile(r"\b(?:REPLACE(?:_[A-Z0-9]+)*|TO\s+CONFIRM)\b")

_ATTRS_RE = r'(?:"[^"]*"|\'[^\']*\'|[^"\'>])*'
SCRIPT_TAG_RE = re.compile(
    r"<script\b(" + _ATTRS_RE + r")>(.*?)</script(?:[\s/][^>]*)?>",
    re.DOTALL | re.IGNORECASE,
)
UNSAFE_CLOSE_SCRIPT_RE = re.compile(r"</script", re.IGNORECASE)
LD_JSON_TYPE_RE = re.compile(
    r"""(?:^|\s)type\s*=\s*"""
    r"""(?:"application/ld\+json"|'application/ld\+json'|application/ld\+json(?=\s|$))""",
    re.IGNORECASE,
)

SERVER_TEMPLATE_RE = re.compile(
    r"""^(?:
        <\?(?:php\b|=)            # <?php ... ?> / <?= ... ?>
      | <%                        # EJS / ERB
    )""",
    re.VERBOSE,
)
COMPONENT_EXPRESSION_RE = re.compile(
    r"""^(?:
        \{\{                      # Vue / Handlebars / Twig
      | \{@html\b                 # Svelte
      | \$\{                      # JS template literal
      | \{\s*[A-Za-z_$][\w$.]*    # JSX expression: {schema} / {JSON.stringify(...)}
    )""",
    re.VERBOSE,
)
COMPONENT_EXTENSIONS = (".jsx", ".tsx", ".vue", ".svelte")

SCHEMA_ORG_CONTEXTS = frozenset(
    {"https://schema.org", "http://schema.org", "https://schema.org/", "http://schema.org/"}
)


def _configure_utf8() -> None:
    """Keep hook stdin/diagnostics UTF-8 safe on legacy Windows console encodings."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")


def _extract_ld_json_blocks(content: str) -> List[str]:
    """Return the bodies of every ``<script type="application/ld+json">`` block."""
    if "</script" not in content.lower():
        return []
    blocks = []
    for attributes, body in SCRIPT_TAG_RE.findall(content):
        if LD_JSON_TYPE_RE.search(attributes):
            blocks.append(body)
    return blocks


def _reject_json_constant(token: str) -> Any:
    """Reject non-standard JSON constants (NaN, Infinity, -Infinity)."""
    raise ValueError(f"Invalid JSON constant: {token}")


def _scan_placeholders(text: str, prefix: str) -> List[str]:
    """Return placeholder diagnostics for serialized JSON or raw block text."""
    found: List[str] = []
    lowered = text.lower()
    for p in BRACKET_PLACEHOLDERS:
        if p.lower() in lowered:
            found.append(f"{prefix}: Contains placeholder text: {p}")
    for placeholder in dict.fromkeys(BARE_PLACEHOLDER_RE.findall(text)):
        found.append(f"{prefix}: Contains placeholder text: {placeholder}")
    return found


def _is_template_expression(block: str, filepath: str = "") -> bool:
    """True when the script body is rendered at runtime rather than literal JSON."""
    if SERVER_TEMPLATE_RE.match(block):
        return True
    if filepath.lower().endswith(COMPONENT_EXTENSIONS):
        return bool(COMPONENT_EXPRESSION_RE.match(block))
    return False


def _is_schema_org_context(value: Any, *, _depth: int = 0, max_depth: int = 64) -> bool:
    """Accept the schema.org context in its string, list and object forms."""
    if _depth > max_depth:
        return False
    if isinstance(value, str):
        return value in SCHEMA_ORG_CONTEXTS
    if isinstance(value, list):
        return any(
            _is_schema_org_context(item, _depth=_depth + 1, max_depth=max_depth)
            for item in value
        )
    if isinstance(value, dict):
        return _is_schema_org_context(
            value.get("@vocab"), _depth=_depth + 1, max_depth=max_depth
        )
    return False


def validate_jsonld(content: str, filepath: str = "") -> List[str]:
    """Validate JSON-LD blocks in HTML content or standalone .jsonld files."""
    errors = []
    is_jsonld_file = filepath.lower().endswith(".jsonld")
    if is_jsonld_file:
        stripped = content.lstrip("\ufeff").strip()
        if not stripped:
            return ["Block 1: Empty .jsonld file"]
        blocks = [stripped]
    else:
        blocks = _extract_ld_json_blocks(content)

    if not blocks:
        return []

    for i, block in enumerate(blocks, 1):
        block = block.lstrip("\ufeff").strip()
        if _is_template_expression(block, filepath):
            continue
        if UNSAFE_CLOSE_SCRIPT_RE.search(block):
            errors.append(
                f"Block {i}: Unsafe HTML sequence '</script' in JSON-LD (script-tag breakout risk; escape as '<\\/script' or '\\u003c/script')"
            )
        if "<!--" in block:
            errors.append(
                f"Block {i}: Unsafe HTML sequence '<!--' in JSON-LD (script-tag breakout risk; escape as '\\u003c!--')"
            )
        try:
            data = json.loads(block, parse_constant=_reject_json_constant)
        except (json.JSONDecodeError, ValueError, RecursionError) as e:
            errors.append(f"Block {i}: Invalid JSON; {e}")
            errors.extend(_scan_placeholders(block, f"Block {i}"))
            continue

        if isinstance(data, list):
            if not data:
                errors.append(f"Block {i}: Empty JSON-LD array")
            for item in data:
                if isinstance(item, dict):
                    errors.extend(_validate_schema_object(item, i))
                else:
                    errors.append(f"Block {i}: JSON-LD list members must be objects")
        elif isinstance(data, dict):
            errors.extend(_validate_schema_object(data, i))
        else:
            errors.append(f"Block {i}: JSON-LD root must be an object or list")

    return errors


def _validate_schema_object(
    obj: dict[str, Any],
    block_num: int,
    *,
    inherited_context: bool = False,
    _depth: int = 0,
    max_depth: int = 64,
) -> List[str]:
    """Validate one schema node, including members of a top-level ``@graph``."""
    errors = []
    prefix = f"Block {block_num}"
    if _depth > max_depth:
        return [f"{prefix}: @graph nesting exceeds max depth ({max_depth})"]

    if "@context" not in obj and not inherited_context:
        errors.append(f"{prefix}: Missing @context")
    elif "@context" in obj and not _is_schema_org_context(obj["@context"]):
        errors.append(f"{prefix}: @context should be 'https://schema.org'")

    graph = obj.get("@graph")
    has_graph = isinstance(graph, (dict, list))

    if "@type" not in obj and not has_graph:
        errors.append(f"{prefix}: Missing @type")

    placeholder_scope = {key: value for key, value in obj.items() if key != "@graph"}
    text = json.dumps(placeholder_scope, ensure_ascii=False)
    errors.extend(_scan_placeholders(text, prefix))

    raw_schema_type = obj.get("@type")
    schema_types = raw_schema_type if isinstance(raw_schema_type, list) else [raw_schema_type]
    if "@type" in obj and (
        not schema_types
        or any(not isinstance(schema_type, str) or not schema_type.strip() for schema_type in schema_types)
    ):
        errors.append(
            f"{prefix}: @type must be a non-empty string or a non-empty list of non-empty strings"
        )

    schema_types = list(
        dict.fromkeys(
            schema_type
            for schema_type in schema_types
            if isinstance(schema_type, str) and schema_type.strip()
        )
    )
    deprecated = {
        "HowTo": "deprecated September 2023",
        "SpecialAnnouncement": "deprecated July 31, 2025",
        "CourseInfo": "retired June 2025",
        "EstimatedSalary": "retired June 2025",
        "LearningVideo": "retired June 2025",
        "ClaimReview": "retired June 2025; fact-check rich results discontinued",
        "VehicleListing": "retired June 2025; vehicle listing structured data discontinued",
    }
    for schema_type in schema_types:
        if schema_type in deprecated:
            errors.append(f"{prefix}: @type '{schema_type}' is {deprecated[schema_type]}")

    if "@graph" in obj:
        if not has_graph:
            errors.append(f"{prefix}: @graph must be an object or list")
        else:
            context_is_inherited = inherited_context or "@context" in obj
            members = [graph] if isinstance(graph, dict) else graph
            if isinstance(graph, list) and not members:
                errors.append(f"{prefix}: @graph is empty")
            for index, item in enumerate(members, 1):
                if not isinstance(item, dict):
                    errors.append(
                        f"{prefix}: @graph member {index} must be an object"
                    )
                    continue
                errors.extend(
                    _validate_schema_object(
                        item,
                        block_num,
                        inherited_context=context_is_inherited,
                        _depth=_depth + 1,
                        max_depth=max_depth,
                    )
                )

    return errors


def _emit_empty() -> None:
    print("{}")


def _resolve_event_and_filepath() -> tuple[Optional[dict[str, Any]], Optional[str]]:
    """Read Antigravity PostToolUse stdin JSON and resolve the edited file path."""
    event: Optional[dict[str, Any]] = None
    try:
        if not sys.stdin.isatty():
            raw = sys.stdin.read(1_048_576)
            if raw.strip():
                parsed = json.loads(raw)
                if isinstance(parsed, dict):
                    event = parsed
    except (OSError, ValueError, RecursionError):
        event = None

    if event and event.get("error"):
        return event, None

    if event:
        tool_call = event.get("toolCall")
        if isinstance(tool_call, dict):
            args = tool_call.get("args")
            if isinstance(args, dict):
                for key in ("Path", "TargetFile", "file_path"):
                    fp = args.get(key)
                    if isinstance(fp, str) and fp and os.path.isfile(fp):
                        return event, fp
        tool_input = event.get("tool_input")
        if isinstance(tool_input, dict):
            fp = tool_input.get("file_path")
            if isinstance(fp, str) and fp and os.path.isfile(fp):
                return event, fp

    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        return event, sys.argv[1]

    return event, None


def main() -> None:
    _configure_utf8()
    event, filepath = _resolve_event_and_filepath()
    if (event and event.get("error")) or not filepath:
        _emit_empty()
        sys.exit(0)

    valid_extensions = (".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".php", ".ejs", ".jsonld")
    if not filepath.lower().endswith(valid_extensions):
        _emit_empty()
        sys.exit(0)

    max_file_bytes = 10 * 1024 * 1024  # 10 MiB
    try:
        if os.path.getsize(filepath) > max_file_bytes:
            _emit_empty()
            sys.exit(0)
    except OSError:
        _emit_empty()
        sys.exit(0)

    try:
        with open(filepath, "r", encoding="utf-8-sig", errors="replace") as f:
            content = f.read()
    except (OSError, IOError):
        _emit_empty()
        sys.exit(0)

    errors = validate_jsonld(content, filepath)
    if not errors:
        _emit_empty()
        sys.exit(0)

    critical_keywords = (
        "placeholder",
        "deprecated",
        "retired",
        "invalid json",
        "script-tag breakout",
        "unsafe html sequence",
    )
    critical = [e for e in errors if any(kw in e.lower() for kw in critical_keywords)]
    warnings = [e for e in errors if e not in critical]

    lines = [f"Saved {filepath}.", "", "JSON-LD Schema Validation Report:"]
    if critical:
        lines.append("Critical errors (fix before shipping):")
        lines.extend(f"- {e}" for e in critical)
    if warnings:
        lines.append("Warnings:")
        lines.extend(f"- {w}" for w in warnings)

    print(json.dumps({"overwriteResult": "\n".join(lines)}, ensure_ascii=False))
    sys.exit(0)


if __name__ == "__main__":
    main()
