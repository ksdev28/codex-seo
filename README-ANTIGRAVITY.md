<p align="center">
  <img src="assets/logo.svg" width="96" height="96" alt="Antigravity SEO logo" />
</p>

<h1 align="center">Antigravity SEO Suite</h1>

<p align="center">
  <b>Comprehensive SEO, Technical Audit, Schema.org, and AI Search (GEO / Agentic) plugin for <a href="https://antigravity.google">Antigravity</a>.</b><br />
  Adapted from <a href="https://github.com/AgriciDaniel/claude-seo">AgriciDaniel/claude-seo</a> (MIT) by <a href="https://github.com/ksdev28">ksdev28</a>.
</p>

<p align="center">
  <a href="#english">English</a> ·
  <a href="#português-br">Português (BR)</a>
</p>

---

<a id="english"></a>

## English

**Antigravity SEO Suite** (`seo`) is a native Antigravity plugin bundling **27 specialized SEO skills**, **17 parallel audit subagents**, **72 hardened Python scripts**, **Schema.org templates**, an **official Google Search updates ledger**, and an **automatic JSON-LD `PostToolUse` validation hook**.

### Key Capabilities

- **Full-Site & Single-Page Audits:** Crawl internal links safely (with SSRF and DNS-rebinding guards), detect industry type (SaaS, E-commerce, Local, Publisher, Agency), fan out specialist subagents in parallel, and synthesize prioritized action plans.
- **Technical SEO & Core Web Vitals:** Inspect `robots.txt`, XML sitemaps, canonicals, TLS/security headers, redirect chains, mobile/viewport ergonomics, JavaScript rendering (CSR vs. SSR via Playwright), and CWV thresholds (`LCP`, `INP`, `CLS`).
- **Content Quality & E-E-A-T:** Evaluate topical depth, readability, thin content thresholds, internal linking, and metadata templates.
- **Schema.org & Automatic JSON-LD Hook:** Detect, validate, and generate structured data (`schema/templates.json`). Every `write_file` / `edit_file` touching `.html`, `.htm`, `.jsx`, `.tsx`, `.vue`, `.svelte`, `.php`, `.ejs`, or `.jsonld` is automatically checked for invalid JSON, placeholder strings, unsafe `</script` sequences, and retired schema types (`HowTo`, `ClaimReview`, etc.).
- **AI Search (GEO) & Agentic Readiness:** Audit AI crawler access, `llms.txt`, passage citability, entity consistency, Lighthouse Agentic Browsing readiness, Markdown delivery, and WebMCP discovery.
- **Local, Maps, E-commerce, Hreflang, Clustering & Drift:** Geo-grid/NAP/GBP checks, Product schema & shopping matrices, `hreflang` i18n validation, SERP-overlap topic clustering, and SQLite SEO drift baselines.
- **Executive Deliverables:** Generates Markdown reports (`FULL-AUDIT-REPORT.md`, `ACTION-PLAN.md`), validated `audit-data.json`, ready-to-paste fix kits, and optional **A4 PDF**, **Interactive HTML Workbench**, and **XLSX** exports.

### Prerequisites

- **Antigravity** (IDE or CLI)
- **Python 3.11 – 3.14** (required by the bundled dependency pins in `requirements.txt`)
- **Git**

### Installation

#### Option A: Antigravity CLI (1 command)

```bash
agy plugin install https://github.com/ksdev28/antigravity-seo
```

#### Option B: Global Manual Install (available in all workspaces)

**Windows (PowerShell):**
```powershell
git clone https://github.com/ksdev28/antigravity-seo.git "$env:USERPROFILE\.gemini\config\plugins\seo"
```

**macOS / Linux:**
```bash
git clone https://github.com/ksdev28/antigravity-seo.git "$HOME/.gemini/config/plugins/seo"
```

#### Option C: Workspace / Project Install (shared with your team via VCS)

Run from the root of your project repository:

```bash
git clone https://github.com/ksdev28/antigravity-seo.git .agents/plugins/seo
```

> Antigravity discovers plugins automatically in `~/.gemini/config/plugins/` (global) and `.agents/plugins/` (workspace). You can toggle or inspect the plugin anytime from Antigravity's **Customizations** view.

### Isolated Python Runtime Setup

All Python tools run through `scripts/runtime.py` inside an isolated virtual environment — your global Python environment stays untouched.

Where the isolated environment and Chromium browser are stored:
- **Windows:** `%LOCALAPPDATA%\antigravity-seo`
- **macOS:** `~/Library/Application Support/antigravity-seo`
- **Linux:** `~/.local/share/antigravity-seo` (or `$XDG_DATA_HOME/antigravity-seo`)

1. **Check runtime status** (non-destructive):
   ```powershell
   # Windows PowerShell
   python "$env:USERPROFILE\.gemini\config\plugins\seo\scripts\runtime.py" doctor --json
   ```
   ```bash
   # macOS / Linux
   python3 "$HOME/.gemini/config/plugins/seo/scripts/runtime.py" doctor --json
   ```

2. **Install Python dependencies + headless Chromium** (needed for live JS rendering and screenshots):
   ```powershell
   # Windows PowerShell
   python "$env:USERPROFILE\.gemini\config\plugins\seo\scripts\runtime.py" setup
   ```
   ```bash
   # macOS / Linux
   python3 "$HOME/.gemini/config/plugins/seo/scripts/runtime.py" setup
   ```
   *(Pass `--skip-browser` if you only want the Python packages without downloading Chromium.)*

### Usage Examples

Once installed, simply ask Antigravity in natural language (or mention a specific skill):

- **Full site audit:** `"Run a full technical, content, Schema.org, and GEO audit on https://example.com"`
- **Single-page audit:** `"Use seo-page to audit https://example.com/pricing"`
- **Schema.org validation & generation:** `"Audit the JSON-LD on my landing page and generate valid Organization + SoftwareApplication schema"`
- **AI Search & Agent Readiness:** `"Check how ready https://example.com is for AI Overviews, ChatGPT, and AI agents (seo-geo and seo-agentic)"`
- **SEO Drift monitoring:** `"Capture an SEO drift baseline for https://example.com and compare changes after deploy"`
- **Google / Bing APIs:** `"Check CrUX field data and Search Console indexation for https://example.com using seo-google"`

### What's Inside

<details>
<summary><b>27 Skills (<code>skills/</code>)</b></summary>

| Group | Skills |
|-------|--------|
| **Orchestrator** | `seo` |
| **Audits & Pages** | `seo-audit`, `seo-page`, `seo-technical`, `seo-content`, `seo-content-brief`, `seo-publish` |
| **Schema, Sitemap & Media** | `seo-schema`, `seo-sitemap`, `seo-images` |
| **AI Search & Experience** | `seo-geo`, `seo-agentic`, `seo-sxo`, `seo-cluster` |
| **Strategy, Growth & Niches** | `seo-plan`, `seo-programmatic`, `seo-competitor-pages`, `seo-drift`, `seo-ecommerce`, `seo-hreflang`, `seo-local`, `seo-maps`, `seo-backlinks`, `seo-flow` |
| **API & Platform Integrations** | `seo-google` (GSC, PSI, CrUX, GA4), `seo-bing` (Bing Webmaster + IndexNow), `seo-shopify` (Shopify Crawler Access) |

</details>

<details>
<summary><b>17 Parallel Subagents (<code>agents/</code>)</b></summary>

`seo-technical`, `seo-content`, `seo-schema`, `seo-sitemap`, `seo-performance`, `seo-visual`, `seo-geo`, `seo-agentic`, `seo-local`, `seo-maps`, `seo-google`, `seo-backlinks`, `seo-cluster`, `seo-sxo`, `seo-drift`, `seo-ecommerce`, `seo-flow`.

All subagents are configured with `subagent: true`, `mainAgent: false`, and native Antigravity tools (`read_file`, `edit_file`, `write_file`, `run_command`, `manage_task`, `search_web`).

</details>

<details>
<summary><b>72 Python Scripts, Templates, Data & Hook</b></summary>

- `scripts/`: SSRF/DNS-rebinding safe fetchers and BFS crawler (`url_safety.py`, `render_page.py`, `crawl_site.py`), 49 deterministic on-page checks (`page_checks.py`), TLS/header checks (`transport_check.py`), sitemap discovery, Schema.org generator, E-E-A-T/readability analyzers, SQLite drift tools, `seo_updates.py`, and PDF/HTML/XLSX report generator (`google_report.py`).
- `schema/templates.json`: Verified Schema.org templates.
- `data/google-updates.json`: Primary-source Google Search update ledger.
- `hooks.json` + `hooks/validate-schema.py`: Automatic `PostToolUse` (`write_file|edit_file`) JSON-LD validator.

</details>

### Optional API Integrations

The plugin works **100% free out of the box without any API keys**. When you want live field metrics or search console data, you can optionally configure:
- **Google APIs (`seo-google`):** PageSpeed Insights, CrUX field data, Google Search Console, GA4.
- **Bing Webmaster & IndexNow (`seo-bing`):** Bing link metrics and instant URL indexing.
- **Backlinks (`seo-backlinks`):** Common Crawl works free without keys; Moz and Bing API keys are optional.
- **Shopify (`seo-shopify`):** Project-local `.shopify-env` Crawler Access signature for uncapped Shopify store crawls.

### Differences from Upstream (`AgriciDaniel/claude-seo`)

- **Native Antigravity packaging:** Uses `plugin.json`, root-level `hooks.json` with Antigravity `PostToolUse` protojson output (`overwriteResult`), and Antigravity subagent YAML frontmatter (`subagent: true`, `mainAgent: false`, native tool names).
- **Portable `<PLUGIN_ROOT>` runtime:** Scripts run via `python "<PLUGIN_ROOT>/scripts/runtime.py"` on Windows, macOS, and Linux without needing `CLAUDE_PLUGIN_ROOT` or bash shims.
- **Omitted Claude-specific files:** Removed Claude MCP mirrors (`seo-dataforseo`, `seo-posthog`, `seo-image-gen`), `pretool-guard.py`, `scripts/claude-seo`, release signing scripts, and the promotional community footer. For SEO image generation (OG images, blog heroes, infographics), use Antigravity's built-in `image-generator` subagent directly.

### Troubleshooting & Uninstall

- **Runtime says `setup required`:** Run `python "<PLUGIN_ROOT>/scripts/runtime.py" setup` and re-check with `doctor --json`.
- **Python version mismatch:** Ensure Python `3.11`–`3.14` is installed (or point `CLAUDE_SEO_PYTHON` to a supported interpreter).
- **Skill name collision:** If you already had a standalone `~/.gemini/config/skills/seo-audit` skill, global standalone skills take precedence over plugin skills — remove or rename the standalone copy if you want the plugin's `seo-audit` to run.
- **Uninstall:** Delete `~/.gemini/config/plugins/seo` (or `.agents/plugins/seo`) and optionally remove the isolated runtime folder (`%LOCALAPPDATA%\antigravity-seo` / `~/.local/share/antigravity-seo`).

---

<a id="português-br"></a>

## Português (BR)

**Antigravity SEO Suite** (`seo`) é um plugin nativo para o **Antigravity** que reúne **27 skills especializadas de SEO**, **17 subagentes paralelos de auditoria**, **72 scripts Python endurecidos**, **templates Schema.org**, um **histórico oficial de updates do Google** e um **hook automático de validação JSON-LD (`PostToolUse`)**.

### Principais Recursos

- **Auditorias Completas e de Página Única:** Rastreamento interno seguro (com proteção contra SSRF e DNS-rebinding), detecção automática do tipo de negócio (SaaS, E-commerce, Local, Publisher, Agência), execução paralela de subagentes especialistas e plano de ação priorizado.
- **SEO Técnico e Core Web Vitals:** Análise de `robots.txt`, sitemaps XML, canonicals, TLS/headers de segurança, cadeias de redirecionamento, responsividade/mobile, renderização JavaScript (CSR vs. SSR via Playwright) e métricas atuais (`LCP`, `INP`, `CLS`).
- **Qualidade de Conteúdo e E-E-A-T:** Avaliação de profundidade temática, legibilidade, páginas rasas (*thin content*), links internos e templates de metadados.
- **Schema.org e Hook Automático de JSON-LD:** Detecção, validação e geração de dados estruturados (`schema/templates.json`). Sempre que `write_file` ou `edit_file` altera arquivos `.html`, `.htm`, `.jsx`, `.tsx`, `.vue`, `.svelte`, `.php`, `.ejs` ou `.jsonld`, o hook verifica JSON inválido, placeholders (`[Business Name]`, `TO CONFIRM`), sequências inseguras (`</script`) e tipos depreciados (`HowTo`, `ClaimReview`, etc.).
- **AI Search (GEO) e Agentic Readiness:** Auditoria de acesso para crawlers de IA, `llms.txt`, citabilidade de trechos, consistência de entidade, Lighthouse Agentic Browsing, entrega em Markdown e descoberta WebMCP.
- **SEO Local, Mapas, E-commerce, Hreflang, Clusters e Drift:** Verificação de GBP/NAP, schema de produtos, validação `hreflang`, clusterização semântica por sobreposição de SERP e monitoramento de regressões de SEO via snapshots em SQLite.
- **Entregáveis Executivos:** Gera `FULL-AUDIT-REPORT.md`, `ACTION-PLAN.md`, `audit-data.json` validado, kit de correções prontas para colar e exportação opcional em **PDF A4**, **HTML Interativo** e **XLSX**.

### Pré-requisitos

- **Antigravity** (IDE ou CLI)
- **Python 3.11 – 3.14** (faixa suportada pelas dependências em `requirements.txt`)
- **Git**

### Instalação

#### Opção A: Antigravity CLI (1 comando)

```bash
agy plugin install https://github.com/ksdev28/antigravity-seo
```

#### Opção B: Instalação Manual Global (disponível em todos os projetos)

**Windows (PowerShell):**
```powershell
git clone https://github.com/ksdev28/antigravity-seo.git "$env:USERPROFILE\.gemini\config\plugins\seo"
```

**macOS / Linux:**
```bash
git clone https://github.com/ksdev28/antigravity-seo.git "$HOME/.gemini/config/plugins/seo"
```

#### Opção C: Instalação por Projeto / Workspace (versionada no repositório)

Execute na raiz do seu projeto:

```bash
git clone https://github.com/ksdev28/antigravity-seo.git .agents/plugins/seo
```

> O Antigravity descobre plugins automaticamente em `~/.gemini/config/plugins/` (global) e `.agents/plugins/` (workspace). Você pode ativar, desativar ou inspecionar o plugin a qualquer momento na aba **Customizations**.

### Configuração do Runtime Python Isolado

Os scripts rodam por meio de `scripts/runtime.py` em um ambiente virtual isolado — seu Python global permanece intacto.

Onde o ambiente isolado e o Chromium ficam salvos:
- **Windows:** `%LOCALAPPDATA%\antigravity-seo`
- **macOS:** `~/Library/Application Support/antigravity-seo`
- **Linux:** `~/.local/share/antigravity-seo` (ou `$XDG_DATA_HOME/antigravity-seo`)

1. **Verificar o status** (somente leitura):
   ```powershell
   # Windows PowerShell
   python "$env:USERPROFILE\.gemini\config\plugins\seo\scripts\runtime.py" doctor --json
   ```
   ```bash
   # macOS / Linux
   python3 "$HOME/.gemini/config/plugins/seo/scripts/runtime.py" doctor --json
   ```

2. **Instalar dependências Python + Chromium headless** (necessário para renderização JS e screenshots):
   ```powershell
   # Windows PowerShell
   python "$env:USERPROFILE\.gemini\config\plugins\seo\scripts\runtime.py" setup
   ```
   ```bash
   # macOS / Linux
   python3 "$HOME/.gemini/config/plugins/seo/scripts/runtime.py" setup
   ```
   *(Adicione `--skip-browser` se quiser instalar apenas os pacotes Python sem baixar o Chromium.)*

### Exemplos de Uso

Depois de instalado, peça naturalmente ao Antigravity (ou cite uma skill específica):

- **Auditoria completa de site:** `"Faça uma auditoria completa de SEO técnico, conteúdo, Schema.org e GEO em https://exemplo.com"`
- **Auditoria de página única:** `"Use seo-page para analisar https://exemplo.com/precos"`
- **Validação e geração de Schema.org:** `"Audite o JSON-LD desta página e gere schemas Organization e SoftwareApplication válidos"`
- **AI Search e Agent Readiness:** `"Avalie o quanto https://exemplo.com está preparado para AI Overviews, ChatGPT e agentes de IA (seo-geo e seo-agentic)"`
- **Monitoramento de Drift:** `"Capture um baseline de SEO drift para https://exemplo.com e compare após o deploy"`
- **APIs do Google / Bing:** `"Consulte dados de CrUX e indexação no Search Console para https://exemplo.com com seo-google"`

### O que vem no Plugin

- **27 Skills (`skills/`):** `seo` (orquestrador), `seo-audit`, `seo-page`, `seo-technical`, `seo-content`, `seo-content-brief`, `seo-publish`, `seo-schema`, `seo-sitemap`, `seo-images`, `seo-geo`, `seo-agentic`, `seo-sxo`, `seo-cluster`, `seo-plan`, `seo-programmatic`, `seo-competitor-pages`, `seo-drift`, `seo-ecommerce`, `seo-hreflang`, `seo-local`, `seo-maps`, `seo-backlinks`, `seo-flow`, `seo-google`, `seo-bing`, `seo-shopify`.
- **17 Subagentes (`agents/`):** `seo-technical`, `seo-content`, `seo-schema`, `seo-sitemap`, `seo-performance`, `seo-visual`, `seo-geo`, `seo-agentic`, `seo-local`, `seo-maps`, `seo-google`, `seo-backlinks`, `seo-cluster`, `seo-sxo`, `seo-drift`, `seo-ecommerce`, `seo-flow`.
- **72 Scripts Python (`scripts/`), Templates (`schema/templates.json`), Dados (`data/google-updates.json`) e Hook (`hooks.json` + `hooks/validate-schema.py`).**

### Integrações Opcionais por API

O plugin funciona **100% gratuitamente sem chaves de API**. Se quiser enriquecer auditorias com dados reais de campo, você pode configurar opcionalmente:
- **Google APIs (`seo-google`):** PageSpeed Insights, CrUX, Search Console e GA4.
- **Bing Webmaster & IndexNow (`seo-bing`):** Dados de links no Bing e submissão instantânea IndexNow.
- **Backlinks (`seo-backlinks`):** Common Crawl funciona sem chave; chaves Moz e Bing são opcionais.
- **Shopify (`seo-shopify`):** Assinatura Crawler Access em `.shopify-env` para rastreamento completo de lojas Shopify.

### Diferenças em relação ao projeto original (`AgriciDaniel/claude-seo`)

- **Empacotamento nativo Antigravity:** `plugin.json`, `hooks.json` na raiz com saída protojson (`overwriteResult`) em `PostToolUse` e frontmatter de subagentes adaptado (`subagent: true`, `mainAgent: false`, ferramentas nativas).
- **Execução portável via `<PLUGIN_ROOT>`:** Os comandos usam `python "<PLUGIN_ROOT>/scripts/runtime.py"` sem depender de `CLAUDE_PLUGIN_ROOT` ou shims bash.
- **Itens específicos do Claude Code removidos:** Espelhos MCP (`seo-dataforseo`, `seo-posthog`, `seo-image-gen`), `pretool-guard.py`, `scripts/claude-seo`, scripts de release e rodapé promocional. Para geração de imagens de SEO (OG, banners, infográficos), utilize diretamente o subagente nativo `image-generator` do Antigravity.

### Solução de Problemas e Desinstalação

- **Runtime acusando `setup required`:** Execute `python "<PLUGIN_ROOT>/scripts/runtime.py" setup` e confirme com `doctor --json`.
- **Versão do Python:** Utilize Python `3.11`–`3.14` (ou defina `CLAUDE_SEO_PYTHON` apontando para um interpretador compatível).
- **Conflito de skill avulsa:** Caso já exista uma skill solta em `~/.gemini/config/skills/seo-audit`, ela tem precedência sobre a skill do plugin — remova ou renomeie a cópia avulsa se quiser usar a versão deste plugin.
- **Desinstalação:** Remova a pasta `~/.gemini/config/plugins/seo` (ou `.agents/plugins/seo`) e, opcionalmente, o ambiente isolado (`%LOCALAPPDATA%\antigravity-seo` / `~/.local/share/antigravity-seo`).

---

## Credits & License

- **Upstream project:** [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) — created by Daniel Agrici (MIT License).
- **Antigravity adaptation & repository maintenance:** [ksdev28](https://github.com/ksdev28).
- **License:** [MIT](LICENSE)
