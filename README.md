# Rastro — painel de rastreamento de vendas

Painel para quem anuncia no Meta, Google ou TikTok e vende produtos digitais (Kiwify, Hotmart, Eduzz e outras). Mostra quanto cada campanha gastou, quanto vendeu e se está dando lucro.

> **Atenção:** esta versão usa **dados de exemplo** gerados no navegador. Ela ainda não recebe vendas reais nem se conecta à API de anúncios. As configurações ficam salvas só no navegador (localStorage).

## O que tem

- **Primeiro acesso:** tela de boas-vindas para escolher o modo (simples ou avançado), a cor da plataforma, o tema e o tamanho da letra.
- **Configuração guiada em 8 etapas:** produto, impostos e custos, webhook, campanha, etiquetas UTM, código da página, proteção automática e resumo final. Cada campo é conferido enquanto a pessoa digita.
- **Modo simples:** quadro "O que fazer agora", com cada campanha em verde, amarelo, vermelho ou cinza e um botão com a ação recomendada.
- **Modo avançado:**
  - 12 indicadores e gráfico diário;
  - campanhas por campanha, conjunto e anúncio, com orçamento ±20% e opção de duplicar;
  - vendas, produtos, regras automáticas, gerador de UTM e integrações;
  - custos por produto e custos fixos, painéis salvos.
- **Acessibilidade:** revisada pelo padrão WCAG 2.1 AA. O axe-core não aponta problemas; alto contraste, navegação por teclado e leitor de tela foram considerados.
- **Guia em PDF** (`guia-rastro.pdf`): 31 páginas com capturas reais anotadas, sumário clicável, marcadores e uma lista de configuração para marcar dentro do próprio PDF.

## Como usar

Abra `index.html` no navegador. Não precisa de instalação nem de servidor. O botão "Guia em PDF" procura `guia-rastro.pdf` na mesma pasta.

## Gerar o guia em PDF de novo

Os scripts ficam em `guia/`:

| Script | O que faz |
| --- | --- |
| `capture.py` | Abre o painel no Chrome (Playwright) e tira as capturas de tela, guardando onde fica cada elemento destacado |
| `annotate.py` | Desenha os números laranja nas capturas e recorta cada uma |
| `content.py` | Monta o PDF (usa `build.py`, que tem os componentes visuais) |

```bash
pip install playwright reportlab pillow pypdf
playwright install chromium          # ou use CHROME_PATH=/caminho/do/chrome
cd guia
python capture.py
python annotate.py
python content.py ../guia-rastro.pdf
```

Fontes usadas: **Fira Sans** e **Archivo Black** (Google Fonts). Se elas não estiverem em `/usr/share/fonts/truetype/google-fonts/ofl/`, aponte a pasta com `FONTS_DIR=/sua/pasta/de/fontes`, que precisa ter as subpastas `firasans/` e `archivoblack/`.

## Próximos passos

- Servidor para receber os webhooks das plataformas e consultar a API de anúncios do Meta. É o que falta para usar com dados reais.
- Teste com leitor de tela de verdade (VoiceOver ou NVDA).
- Versão do guia em PDF com marcações de acessibilidade.
