import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *


def story():
    CHAPTERS.clear(); Check.i = 0
    s = [NextPageTemplate('body'), PageBreak()]

    # ---------- SUMÁRIO ----------
    s += [Anchor('sumario', 'Sumário', 'cob'), P('Sumário', ParagraphStyle('t', parent=h2, fontSize=26, leading=30, textColor=COB)),
          P('Clique em qualquer cartão para ir direto ao capítulo. Em todas as páginas, o botão <b>Sumário</b> no topo traz você de volta aqui, e <b>Abrir o painel</b> abre o Rastro.', lead)]
    toc_pos = len(s)  # tiles inseridos no fim, quando todos os capítulos forem conhecidos

    # ---------- COMECE AQUI ----------
    s += [PageBreak()] + chapter('comece', 0, 'Comece aqui', 'O caminho mais curto até o primeiro resultado.', 'org',
                                  ['O que o Rastro faz, em uma frase', 'Os 5 passos da configuração', 'Uma lista para marcar o que você já fez'])
    s += [P('O Rastro junta duas informações que normalmente ficam separadas: <b>quanto você gastou</b> em cada anúncio e <b>quanto vendeu</b> por causa dele. Com isso, mostra quais campanhas dão lucro e quais estão queimando dinheiro.', lead)]
    s += [P('Como a venda chega até o painel', h2),
          flow3([('Anúncio', 'A pessoa clica no anúncio com as etiquetas UTM.'), ('Página', 'O código da página guarda as etiquetas.'), ('Checkout', 'A plataforma registra a venda com as etiquetas.'),
                 ('Webhook', 'A plataforma avisa o painel a cada venda.'), ('Painel', 'A venda entra na campanha certa.')]), Spacer(1, 10)]
    s += [box('As imagens deste guia usam <b>dados de exemplo</b>. Nada do que você clicar no painel afeta suas campanhas reais enquanto ele estiver nesse modo.', 'atenção')]
    s += [PageBreak(), P('Sua lista de configuração', ParagraphStyle('t2', parent=h2, fontSize=22, leading=26, textColor=PAL['org'][0])), P('Marque cada item quando terminar. As caixas funcionam no Adobe Reader, no navegador e na maioria dos leitores de PDF. Cada item leva ao capítulo que explica como fazer.', lead), Spacer(1, 5)]
    for t, c in [('Escolhi o modo (Simples ou Avançado), a cor e o tamanho da letra', 'org'), ('Informei o produto, o preço e a plataforma', 'cob'),
                 ('Informei o imposto e o custo por venda', 'teal'), ('Colei o webhook na plataforma e o teste deu certo', 'mag'),
                 ('Cadastrei a campanha com o mesmo nome do Gerenciador de Anúncios', 'vio'), ('Colei as etiquetas em todos os anúncios e conferi no painel', 'grn'),
                 ('Instalei o código na página e o teste rápido deu certo', 'org'), ('Liguei a proteção automática', 'cob')]:
        s += [Check(t, c), Spacer(1, 2)]
    s += [Spacer(1, 10), buttons(Button('Abrir o painel', url=URL, color=PAL['org'][0]), Button('Ir para a configuração guiada', dest='wizard', color=COB)), Spacer(1, 14),
          box('Travou em alguma etapa? Dentro do painel, o botão redondo <b>Ajuda</b> no canto inferior esquerdo explica a tela em que você está.', 'dica')]

    # ---------- GLOSSÁRIO ----------
    s += [PageBreak()] + chapter('palavras', 1, 'Palavras que você vai ver', 'Os termos do tráfego pago, sem complicação.', 'vio',
                                 ['O que cada sigla quer dizer', 'Qual número olhar primeiro', 'Onde tirar dúvidas dentro do painel'])
    s += [glossary_grid([('Lucro', 'O que sobra depois de pagar anúncios, taxas, impostos e custos. É o número mais importante.'),
                         ('Dinheiro que entrou', 'O valor das vendas aprovadas, já sem a taxa da plataforma de vendas. Também chamado de faturamento líquido.'),
                         ('ROAS (retorno do anúncio)', 'Quanto voltou para cada R$ 1 gasto em anúncio. ROAS 2 = voltaram R$ 2.'),
                         ('CPA (custo por venda)', 'Quanto de anúncio foi preciso para fazer uma venda.'),
                         ('Limite por venda', 'O máximo que você pode gastar em anúncio por venda sem ter prejuízo. O painel calcula para você.'),
                         ('UTM (etiquetas)', 'Textos no fim do link do anúncio que dizem de qual campanha, conjunto e anúncio a pessoa veio.'),
                         ('Webhook', 'O aviso automático que a plataforma de vendas manda ao painel a cada venda.'),
                         ('Campanha, conjunto e anúncio', 'Os três níveis do Gerenciador: objetivo, público e orçamento, e o criativo.'),
                         ('Venda pendente', 'Pix ou boleto gerado e ainda não pago. Pode virar venda aprovada.'),
                         ('Ticket médio', 'O valor médio de cada venda aprovada.')])]
    s += [box('No painel, todo termo difícil tem um <b>?</b> ao lado. Clique nele para ler a explicação sem sair da tela.', 'dica'), Shot('term_pop', maxh=62 * mm)]

    # ---------- PRIMEIRO ACESSO ----------
    s += [PageBreak()] + chapter('acesso', 2, 'Primeiro acesso', 'A tela de boas-vindas e as escolhas iniciais.', 'teal',
                                 ['Modo simples ou avançado', 'Cor, tema e tamanho da letra', 'Como começar a configuração'])
    s += [P('Na primeira vez que você abre o painel aparece a tela <b>Bem-vindo ao Rastro</b>. Tudo o que você escolher aqui pode ser mudado depois.', lead),
          Shot('welcome', maxh=112 * mm), Spacer(1, 6),
          legend(['<b>Estou começando</b> (recomendado): modo simples, com explicações e configuração guiada. Ao lado, <b>Já tenho experiência</b> abre o modo avançado.',
                  '<b>Cor da plataforma</b>: azul, verde-petróleo, vinho, laranja ou grafite.',
                  '<b>Tema</b>: automático (segue o seu aparelho), claro ou escuro.',
                  '<b>Tamanho da letra</b>: de Menor a Maior. Os gráficos acompanham.',
                  '<b>Começar configuração guiada</b> abre o passo a passo. “Explorar o painel primeiro” deixa para depois.'])]

    # ---------- CONFIGURAÇÃO GUIADA ----------
    s += [PageBreak()] + chapter('wizard', 3, 'Configuração guiada', '8 etapas que conferem tudo enquanto você preenche.', 'cob',
                                 ['Cada etapa com a tela de verdade', 'Como o painel avisa quando algo está errado', 'O que fazer se quiser deixar algo para depois'])
    s += [P('O botão <b>Configuração guiada</b> fica no topo da tela, no menu lateral e no destaque da tela inicial. A lista à esquerda mostra em que etapa você está; as etapas prontas ganham um ✓.', lead),
          box('Se um campo estiver errado, ele fica <b>vermelho</b> e uma frase explica como corrigir. Não dá para avançar com erro. <b>Salvar e sair</b> guarda tudo, e você continua de onde parou.', 'dica')]
    W_ = [
        ('wiz1', 1, 'Seu produto', 'Nome, preço e onde você vende. Aqui clicamos em Próximo com o preço vazio, para mostrar os avisos.',
         ['A lista de etapas. A atual fica destacada.', 'Nome do produto. Pelo menos 3 letras.', 'Aviso de erro: o preço ficou vazio. Escreva só números, como 97 ou 97,90.', 'Escolha a plataforma. “Outra” pede nome e taxas.', '<b>Próximo</b> só avança quando está tudo certo.']),
        ('wiz2', 2, 'Impostos e custos', 'O painel calcula o seu <b>limite por venda</b>.',
         ['Escolha como paga imposto: MEI, Simples Nacional, “Não sei” (usa 6%) ou outro valor.', 'Custo por venda: entrega, brinde, coprodutor. Se não tiver, 0.', 'O resultado: o máximo que cada venda pode custar em anúncio.']),
        ('wiz3', 3, 'Conectar a plataforma', 'Liga a sua plataforma ao painel. Você faz uma vez só.',
         ['Copie o endereço do webhook.', 'Siga os passos da sua plataforma e marque os eventos de venda.', 'Marque esta caixa depois de colar e salvar.', 'Clique em <b>Testar conexão</b>. Quando der certo, fica verde.']),
        ('wiz4', 4, 'Sua campanha', 'A campanha aparece no painel na hora.',
         ['Nome igual ao do Gerenciador de Anúncios.', '<b>Sugerir um nome</b> preenche um modelo para você.', 'Orçamento por dia, em reais.', 'Link da página de vendas, limpo, começando com https://', 'Quantas vendas por dia a campanha precisa fazer para não dar prejuízo.']),
        ('wiz5err', 5, 'Etiquetas no anúncio', 'Aqui colamos de propósito um texto errado, para mostrar a conferência.',
         ['Copie as etiquetas com o botão.', 'Exemplo de como o campo fica no anúncio.', 'Cole aqui o que você colou no anúncio, para conferir.', 'O painel encontrou o erro e explica: tirar o “?” do começo.']),
        ('wiz6', 6, 'Página de vendas', 'O código leva as etiquetas da página até o pagamento.',
         ['Copie o código.', 'Escolha onde sua página foi feita e veja a dica certa.', 'Teste rápido: abra este link, clique em comprar e cole o endereço do pagamento.']),
        ('wiz7', 7, 'Proteção automática', 'Regras que agem sozinhas, já com o valor calculado.',
         ['Pausar a campanha se a venda ficar cara demais. Recomendado deixar ligada.', 'O valor vem do seu limite por venda. Dá para mudar.', 'Aumentar o orçamento quando o retorno estiver bom. Comece desligada.']),
        ('wiz8', 8, 'Pronto', 'Resumo do que foi feito e do que ficou para depois.',
         ['Tudo certo!', 'Cada etapa com Feito, Fazer depois ou Pendente. “Fazer agora” volta à etapa.', '<b>Cadastrar outra campanha</b> repete só as etapas da campanha.', '<b>Ir para o meu painel</b> fecha o assistente.']),
    ]
    first = True
    for img, n, t, d, leg in W_:
        if not first: s += [PageBreak()]
        first = False
        s += [KeepTogether([Anchor('etapa%d' % n, 'Etapa %d: %s' % (n, t), None, level=1), step_label(n, t, ['cob', 'teal', 'mag', 'org', 'vio', 'grn', 'cob', 'teal'][n - 1]), Spacer(1, 5), P(d, body), Shot(img, maxh=(122 if n > 1 else 112) * mm), Spacer(1, 6), legend(leg)])]
        if img == 'wiz5err':
            s += [box('Erros que o painel reconhece: link inteiro colado, “?” no começo, espaços, aspas especiais, etiqueta faltando e chaves {{ }} apagadas.', 'exemplo')]
        if img == 'wiz3':
            s += [box('As etapas 3, 5 e 6 têm <b>Fazer depois</b>. Elas ficam marcadas e aparecem no final com o botão <b>Fazer agora</b>.', 'dica')]

    # ---------- INÍCIO SIMPLES ----------
    s += [PageBreak()] + chapter('inicio', 4, 'Tela inicial (modo simples)', 'O que fazer agora, em linguagem simples.', 'grn',
                                 ['O quadro “O que fazer agora”', 'O que significam as cores', 'Os números com explicação'])
    s += [Shot('home_simple', maxh=100 * mm), Spacer(1, 6),
          legend(['O título diz em uma frase quanto você ganhou ou perdeu no período.', 'Troque entre <b>Simples</b> e <b>Avançado</b> quando quiser.', '<b>Configuração guiada</b>: volta ao passo a passo.',
                  '<b>Aa Aparência</b>: letra, tema, cor e som.', 'Cada campanha com uma cor e uma frase explicando o motivo.', 'Botão pronto com a ação recomendada.', 'Botão <b>Ajuda</b>: explica a tela em que você está.'], cols=2)]
    sem = Table([[P('<font color="white"><b>Verde</b><br/>Dando lucro. Dá para aumentar aos poucos.</font>', cell), P('<font color="white"><b>Amarelo</b><br/>No limite. Teste anúncios novos.</font>', cell),
                  P('<font color="white"><b>Vermelho</b><br/>Dando prejuízo. O recomendado é pausar.</font>', cell), P('<font color="white"><b>Cinza</b><br/>Sem dados ainda. Aguarde.</font>', cell)]], colWidths=[CW / 4] * 4)
    sem.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, 0), HexColor('#2b8a3e')), ('BACKGROUND', (1, 0), (1, 0), HexColor('#b06d00')), ('BACKGROUND', (2, 0), (2, 0), HexColor('#c8202f')),
                             ('BACKGROUND', (3, 0), (3, 0), HexColor('#5d6890')), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 8),
                             ('BOTTOMPADDING', (0, 0), (-1, -1), 9), ('LINEAFTER', (0, 0), (-2, 0), 2, colors.white), ('ROUNDEDCORNERS', [8, 8, 8, 8])]))
    s += [PageBreak(), P('O que as cores querem dizer', h2), sem, Spacer(1, 8), P('A comparação é sempre com o seu <b>limite por venda</b>: o que sobra de cada venda depois de taxas, impostos e custos.', body),
          KeepTogether([P('Os números, explicados', h2), Shot('kpis_simple', maxh=70 * mm), Spacer(1, 4),
          legend(['Cada quadro tem uma frase dizendo o que o número significa.', 'O <b>?</b> abre a explicação do termo.'])])]

    # ---------- AVANÇADO ----------
    s += [PageBreak()] + chapter('avancado', 5, 'Modo avançado', 'Todas as métricas, filtros e ferramentas.', 'mag',
                                 ['Filtros de período, produto, conta e pagamento', 'O gráfico diário', 'Para onde foi o dinheiro'])
    s += [Shot('home_adv', maxh=112 * mm), Spacer(1, 5),
          legend(['Filtros: período (inclusive personalizado), plataforma, produto, conta de anúncio e forma de pagamento.', '12 indicadores, cada um comparado com o período anterior.', 'Gráfico diário de faturamento, gasto e lucro.'])]
    s += [PageBreak(), KeepTogether([P('Gráfico, meta e WhatsApp', h2), Shot('chart', maxh=95 * mm), Spacer(1, 5),
          legend(['Barra colorida: faturamento. Barra cinza: gasto. Bolinha: lucro do dia.', 'Passe o mouse sobre um dia para ver os valores.', 'Meta de lucro do período.', '<b>Copiar resumo para WhatsApp</b>: monta a mensagem para o sócio ou cliente.'], cols=2)])]
    s += [KeepTogether([P('Melhores campanhas e para onde foi o dinheiro', h2), Shot('where', maxh=78 * mm), Spacer(1, 5),
          legend(['As cinco campanhas que mais lucraram no período.', 'Quanto do faturamento foi para anúncios, taxas, impostos, custos e lucro.'])])]

    # ---------- CAMPANHAS ----------
    s += [PageBreak()] + chapter('campanhas', 6, 'Campanhas', 'Comparar, pausar, mudar orçamento e duplicar.', 'org',
                                 ['Os três níveis: campanha, conjunto e anúncio', 'Mudar orçamento com um clique', 'A coluna Situação'])
    s += [Shot('camps', maxh=100 * mm), Spacer(1, 5),
          legend(['Nível: Campanhas, Conjuntos ou Anúncios.', 'Busca pelo nome.', 'Liga e desliga a campanha.', '<b>−</b> e <b>+</b> mudam o orçamento em 20%.', '<b>Situação</b>: verde, amarelo, vermelho ou cinza, com a explicação ao passar o mouse.', '<b>Duplicar</b> cria uma cópia pausada para testar.'], cols=2),
          box('Mude o orçamento aos poucos. Uma campanha precisa de alguns dias para “aprender” antes de você decidir.', 'dica'),
          box('Um produto de R$ 37 deixa cerca de R$ 31 depois da taxa. Se cada venda custa R$ 40 em anúncio, a campanha perde dinheiro em cada venda.', 'exemplo')]

    # ---------- VENDAS E PRODUTOS ----------
    s += [PageBreak()] + chapter('vendas', 7, 'Vendas e produtos', 'Cada pedido e o ranking dos seus produtos.', 'vio',
                                 ['Filtrar vendas por status', 'Importar uma planilha', 'Qual produto dá mais lucro'])
    s += [Shot('sales', maxh=84 * mm), Spacer(1, 5),
          legend(['Status: todas, aprovadas, pendentes, reembolsadas ou recusadas.', 'Busca por produto, campanha ou anúncio.', '<b>Copiar tabela</b> para colar no Excel ou Google Planilhas.', 'Cada status tem uma cor.'], cols=2),
          P('Importar suas vendas (CSV)', h3), P('Cole as linhas da sua planilha nesta ordem: data e hora, produto, plataforma, pagamento, status, valor e utm_campaign, separadas por ponto e vírgula.', body),
          codebox('2026-11-27 14:32;Ebook Receitas Fit;Kiwify;Pix;aprovada;37,00;[CBO] Receitas Fit | Frio | Advantage+|120210'),
          KeepTogether([P('Produtos', h2), Shot('prods', maxh=50 * mm), Spacer(1, 4), legend(['Ranking por lucro, com margem, ROAS e reembolsos de cada produto.'])])]

    # ---------- REGRAS ----------
    s += [PageBreak()] + chapter('regras', 8, 'Regras automáticas', 'O painel vigia suas campanhas por você.', 'teal',
                                 ['Como montar uma regra', 'Quando as regras agem', 'Onde ver o que elas fizeram'])
    s += [Shot('rules', maxh=95 * mm), Spacer(1, 5),
          legend(['Uma regra: <b>Se</b> [métrica] [período] <b>for</b> [maior/menor que] [valor] <b>então</b> [ação].', 'Liga e desliga a regra.', '<b>Verificar agora</b> roda todas as regras na hora.', '<b>Nova regra</b> cria uma linha para preencher.'], cols=2),
          box('As regras rodam a cada minuto enquanto a página está aberta e a cada venda nova. Cada regra age no máximo uma vez por dia em cada campanha.', 'dica'),
          box('Comece pelas regras de proteção (pausar). Só depois ligue as de escala (aumentar orçamento).', 'atenção')]

    # ---------- LINKS UTM ----------
    s += [PageBreak()] + chapter('links', 9, 'Links UTM', 'As etiquetas para Meta, Google e TikTok.', 'cob',
                                 ['Gerar as etiquetas de cada plataforma', 'Onde colar no anúncio', 'O código da página'])
    s += [Shot('links', maxh=100 * mm), Spacer(1, 5),
          legend(['Escolha Meta Ads, Google Ads ou TikTok Ads.', 'Copie as etiquetas para o campo “Parâmetros de URL” do anúncio.', 'Copie o código para o rodapé da sua página de vendas.']),
          P('As etiquetas do Meta ficam assim:', small),
          codebox('utm_source=FB&amp;utm_campaign={{campaign.name}}|{{campaign.id}}&amp;utm_medium={{adset.name}}|{{adset.id}}&amp;utm_content={{ad.name}}|{{ad.id}}&amp;utm_term={{placement}}'),
          box('Não apague as chaves {{ }}. É o Facebook que troca cada uma pelo nome real da campanha, do conjunto e do anúncio.', 'atenção')]

    # ---------- INTEGRAÇÕES ----------
    s += [PageBreak()] + chapter('integ', 10, 'Integrações', 'Ligar Kiwify, Hotmart, Eduzz ou outra plataforma.', 'mag',
                                 ['O endereço do webhook de cada plataforma', 'Venda de teste', 'Adicionar outra plataforma'])
    s += [Shot('integ', maxh=100 * mm), Spacer(1, 5),
          legend(['Um cartão para cada plataforma.', 'O endereço do webhook. Dá para trocar pelo seu e voltar ao gerado.', '<b>Enviar venda de teste</b> confere se a ligação está funcionando.']),
          PageBreak(), KeepTogether([P('Usar outra plataforma', h2), P('Vende em Braip, Monetizze, Perfect Pay, Ticto, Cakto ou checkout próprio? Cadastre a plataforma aqui.', body), Shot('addplat', maxh=80 * mm), Spacer(1, 5),
          legend(['Nome da plataforma (Braip, Monetizze, Ticto…).', 'Endereço do webhook, ou em branco para o painel gerar.', 'Taxa em % e taxa fixa por venda.', '<b>Adicionar plataforma</b>: ela passa a aparecer nos filtros e no lucro.'], cols=2)]),
          box('O endereço precisa começar com https://. Nunca cole senhas ou chaves secretas nesse campo.', 'atenção')]

    # ---------- CUSTOS ----------
    s += [PageBreak()] + chapter('custos', 11, 'Custos e impostos', 'Para o lucro do painel ser o lucro de verdade.', 'grn',
                                 ['Imposto e meta', 'Custo de cada produto e custos fixos', 'Painéis salvos'])
    s += [Shot('ajustes', maxh=100 * mm), Spacer(1, 5),
          legend(['Imposto sobre o faturamento e meta de lucro por dia.', 'Custo de cada produto por venda.', 'Custos fixos do mês (ferramentas, equipe). O painel divide por dia.', 'Painéis salvos: guarde filtros para separar produtos ou clientes.'], cols=2),
          codebox('Lucro = dinheiro que entrou - anúncios - impostos - custo dos produtos - custos de operação'),
          box('Faturamento bruto de R$ 1.100, líquido de R$ 1.000, anúncios R$ 600, imposto 6% (R$ 66), custo dos produtos R$ 40 e custos fixos R$ 15 no dia. Lucro = R$ 279.', 'exemplo')]

    # ---------- APARÊNCIA E AJUDA ----------
    s += [PageBreak()] + chapter('aparencia', 12, 'Aparência e ajuda', 'Deixe o painel do seu jeito.', 'org',
                                 ['Letra maior, tema escuro e cores', 'Alto contraste e som de venda', 'O botão Ajuda e o celular'])
    t = Table([[Shot('look', width=CW / 2 - 4 * mm, maxh=100 * mm), Shot('help', width=CW / 2 - 4 * mm, maxh=100 * mm)]], colWidths=[CW / 2, CW / 2])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    s += [t, Spacer(1, 6),
          legend(['Tamanho da letra: Menor, Normal, Grande ou Maior.', 'Tema claro, escuro ou automático.', 'Cor da plataforma (também no rodapé do menu).', 'Alto contraste e som a cada venda aprovada.'], cols=2),
          P('Ao lado, à direita: o painel de <b>Ajuda</b>, que explica a tela atual em poucos passos e tem um botão para este guia.', small),
          PageBreak(), P('Tema escuro com a cor vinho', h2), Shot('dark_vinho', maxh=95 * mm)]
    t = Table([[Shot('mobile', width=55 * mm, maxh=100 * mm), [P('No celular', h2), P('O painel se adapta à tela pequena: o menu vira uma faixa que rola para o lado, os filtros quebram em linhas e o assistente mostra só a etapa atual.', body),
                                                               box('Na tela pequena, deixe a letra em <b>Grande</b> e use o modo <b>Simples</b>.', 'dica', width=CW - 64 * mm, raw=True)]]], colWidths=[62 * mm, CW - 62 * mm])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    s += [Spacer(1, 6), t]

    # ---------- PROBLEMAS ----------
    s += [PageBreak()] + chapter('problemas', 13, 'Problemas comuns', 'O que fazer quando algo parece errado.', 'vio',
                                 ['As dúvidas mais frequentes', 'Onde corrigir cada uma', 'Como receber vendas reais'])
    s += [buttons(Button('Abrir o painel', url=URL, color=PAL['vio'][0]), Button('Voltar ao sumário', dest='sumario', color=COB)), Spacer(1, 8)]
    s += faq([('Muitas vendas aparecem como “Sem rastreio”', 'O código não está na página ou as etiquetas não foram coladas no anúncio. Refaça as etapas 5 e 6 da configuração guiada.'),
              ('O número de vendas é diferente do Facebook', 'Normal. O Facebook estima pelo pixel; o painel conta as vendas que a plataforma confirmou.'),
              ('Prejuízo quando filtro por Pix', 'O gasto com anúncios não é separado por forma de pagamento. Use esse filtro para ver quantidade e aprovação, não lucro.'),
              ('Muitas vendas pendentes', 'Pix e boletos gerados e não pagos. Mandar uma mensagem de lembrete costuma recuperar parte delas.'),
              ('Uma regra pausou a campanha errada', 'Veja em Regras automáticas › “O que as regras fizeram”. Ative a campanha de novo e ajuste o valor.'),
              ('Minhas configurações sumiram', 'Elas ficam no navegador. Em outro computador ou aba anônima é preciso configurar de novo.'),
              ('As vendas reais não aparecem', 'Nesta versão o painel usa dados de exemplo. Para vendas reais, ele precisa de um servidor que receba os webhooks e consulte a API de anúncios.')])

    # ---------- SUMÁRIO (tiles) ----------
    tiles = [TocTile(k, n, t, sb, c) for k, n, t, c, sb in CHAPTERS]
    rows = [tiles[i:i + 2] + ([''] if len(tiles[i:i + 2]) == 1 else []) for i in range(0, len(tiles), 2)]
    tt = Table(rows, colWidths=[CW / 2, CW / 2])
    tt.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    s[toc_pos:toc_pos] = [tt, Spacer(1, 8), buttons(Button('Abrir o painel', url=URL), Button('Começar pelo “Comece aqui”', dest='comece', color=PAL['org'][0]))]
    return s


def build(out):
    for _ in range(2):
        STATE['chap'] = None
        doc = BaseDocTemplate(out, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=20 * mm, bottomMargin=20 * mm,
                              title='Guia do Rastro', author='Rastro', subject='Guia para iniciantes do painel de rastreamento de vendas', lang='pt-BR')
        doc.addPageTemplates([PageTemplate('cover', [Frame(M, M, CW, H - 2 * M, id='c')], onPage=cover),
                              PageTemplate('body', [Frame(M, 18 * mm, CW, H - 38 * mm, id='b')], onPageEnd=page)])
        doc.build(story())
    print('pages', STATE['pages'])


if __name__ == '__main__':
    build(sys.argv[1])
