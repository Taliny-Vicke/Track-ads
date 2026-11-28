# Rastro — painel de rastreamento de vendas

Painel para quem anuncia no Meta, Google ou TikTok e vende produtos digitais (Kiwify, Hotmart, Eduzz e outras). Mostra quanto cada campanha gastou, quanto vendeu e se está dando lucro.

> **Atenção:** esta versão ainda não recebe vendas reais por webhook nem se conecta à API de anúncios. Os perfis e os dados ficam salvos só no navegador (localStorage): em outro computador ou navegador, a lista de perfis começa vazia.

## O que tem

- **Perfis de usuário (sem senha):** ao abrir, a tela "Quem vai usar o Rastro?" lista os perfis e permite criar um novo. Cada perfil guarda as próprias campanhas, vendas, gastos e configurações. Também dá para renomear ou excluir um perfil, com dupla confirmação.
  - **Perfil novo começa zerado.** Os dados vêm da configuração guiada, das vendas recebidas, da importação de CSV e do botão **Lançar gasto**, que serve para informar quanto se gastou em cada campanha enquanto o painel ainda não puxa o gasto do Facebook.
  - **Perfil "Aprender com exemplos":** tem dados fictícios e um **tour guiado** de 12 passos que explica cada parte da tela.
  - **Limpar dados de rastreamento:** em Custos e impostos. Apaga só os dados do perfil aberto, com duas etapas de confirmação.
- **Primeiro acesso:** tela de boas-vindas para escolher o modo (simples ou avançado), a cor da plataforma, o estilo, o tema e o tamanho da letra.
- **Aparência:**
  - 8 cores, cada uma com um fundo claro que combina: Oceano, Céu, Petróleo, Floresta, Violeta, Vinho, Terracota e Grafite;
  - 3 estilos: **Vibrante** (topo colorido), **Suave** (tudo claro, com toques de cor) e **Branco** (tudo branco, cor só nos botões e gráficos);
  - tema claro ou escuro, tamanho da letra, alto contraste e som de venda.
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

## Publicar no Vercel

O projeto é um site estático: não tem etapa de build nem dependências para instalar.

1. Entre em [vercel.com](https://vercel.com) e clique em **Add New… › Project**.
2. Em **Import Git Repository**, escolha `Track-ads`. Se ele não aparecer, clique em **Adjust GitHub App Permissions** e libere o repositório.
3. Na tela de configuração, deixe assim:
   - **Framework Preset:** `Other`
   - **Root Directory:** `./`
   - **Build Command:** vazio (desligue o botão Override se estiver ligado)
   - **Output Directory:** vazio (o Vercel publica a pasta raiz)
   - **Install Command:** vazio
4. Clique em **Deploy**. Em cerca de um minuto o painel fica em `https://<nome-do-projeto>.vercel.app`.

A partir daí, cada envio para a branch de produção publica o site de novo sozinho. Cada pull request ganha um link de pré-visualização próprio.

O que o `vercel.json` faz:
- Força o Framework Preset **Other** (`"framework": null`) e pula a instalação de pacotes. Sem isso, o Vercel vê os scripts Python da pasta `guia/` e tenta publicar o projeto como uma aplicação Python, o que dá o erro `PYTHON_ENTRYPOINT_NOT_FOUND`.
- `/guia` leva ao `guia-rastro.pdf`, que abre no navegador em vez de baixar.
- Liga cabeçalhos básicos de segurança.

O `.vercelignore` deixa os scripts do guia (`guia/`) fora do site.

> As configurações de cada pessoa continuam salvas só no navegador dela. Para dados reais e compartilhados ainda é preciso um servidor (veja "Próximos passos").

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
