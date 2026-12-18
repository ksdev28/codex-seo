# SEO Suite para Codex

Esta distribuição adapta [antigravity-seo](https://github.com/ksdev28/antigravity-seo) para a descoberta de skills do Codex. O conteúdo SEO e os scripts Python foram preservados. O snapshot baixado da branch `main` contém 26 diretórios com `SKILL.md`; acrescentei a skill `seo-audit` que a documentação mencionava, totalizando 27 skills instaladas.

## Instalação

Requer Python 3.11–3.14. Execute a partir da pasta desta distribuição:

```powershell
# Instalação no projeto atual
python install-codex.py --scope project --project "C:\caminho\do\projeto"

# Instalação para todos os projetos do usuário
python install-codex.py --scope user
```

No macOS/Linux, use `python3` nos mesmos comandos. O instalador para se qualquer skill `seo-*` já existir; revise os diretórios antes de usar `--force`, que substitui a instalação SEO anterior. Reinicie o Codex ou abra uma nova conversa após instalar.

As skills ficam em `.agents/skills/seo*` e os scripts, modelos e dados compartilhados em `.agents/seo-suite`. O caminho de `<PLUGIN_ROOT>` nas skills significa essa última pasta. Para verificar o runtime:

```powershell
python "C:\caminho\do\projeto\.agents\seo-suite\scripts\runtime.py" doctor --json
```

O comando `setup` do mesmo script prepara o ambiente Python isolado e o Chromium quando você precisar executar auditorias. Ele baixa dependências; execute conscientemente.

## Uso

Peça em linguagem natural, por exemplo: “Use a skill seo-page para auditar https://example.com”. Os exemplos `/seo ...` herdados são descrições de intenção, não comandos slash registrados no Codex.

Os arquivos em `agents/` são prompts de referência. Codex não carrega o formato `subagent: true` do Antigravity; a skill principal orienta a executar as verificações especializadas e pode delegar apenas quando o ambiente disponibilizar agentes. O `hooks.json` original também não é instalado como hook automático. Para verificar manualmente um arquivo JSON-LD após editar:

```powershell
python "C:\caminho\do\projeto\.agents\seo-suite\hooks\validate-schema.py" "C:\caminho\do\projeto\pagina.html"
```

As integrações opcionais (Google, Bing, Shopify etc.) continuam dependentes de credenciais e configuração próprias. O instalador não cria nem altera credenciais.

## Origem e licença

Adaptação para Codex baseada em antigravity-seo v2.7.1, de ksdev28, derivado de AgriciDaniel/claude-seo. Consulte `LICENSE` (MIT) e o `README-ANTIGRAVITY.md` original.

