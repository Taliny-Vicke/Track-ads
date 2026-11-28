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
                                  ['O que o Rastro faz, em uma frase', 'Perfil de exemplo ou perfil seu', 'Uma lista para marcar o que você já fez'])
    s += [P('O Rastro junta duas informações que normalmente ficam separadas: <b>quanto você gastou</b> em cada anúncio e <b>quanto vendeu</b> por causa dele. Com isso, mostra quais campanhas dão lucro e quais estão queimando dinheiro.', lead)]
    s += [P('Como a venda chega até o painel', h2),
          flow3([('Anúncio', 'A pessoa clica no anúncio com as etiquetas UTM.'), ('Página', 'O código da página guarda as etiquetas.'), ('Checkout', 'A plataforma registra a venda com as etiquetas.'),
                 ('Webhook', 'A plataforma avisa o painel a cada venda.'), ('Painel', 'A venda entra na campanha certa.')]), Spacer(1, 10)]
    s += [P('Por onde começar', h2),
          flow3([('Aprender', 'Entre em “Aprender com exemplos” e faça o tour de 1 minuto.'), ('Criar perfil', 'Crie o seu perfil. Ele começa zerado.'), ('Configurar', 'Siga a configuração guiada, etapa por etapa.'), ('Acompanhar', 'Veja no Início o que fazer com cada campanha.')]), Spacer(1, 8),
          box('As imagens deste guia mostram o perfil de exemplo, com dados fictícios. No seu perfil os números começam em zero e vão aparecendo conforme as vendas chegam.', 'atenção')]
    s += [PageBreak(), P('Sua lista de configuração', ParagraphStyle('t2', parent=h2, fontSize=22, leading=26, textColor=PAL['org'][0])), P('Marque cada item quando terminar. As caixas funcionam no Adobe Reader, no navegador e na maioria dos leitores de PDF. Cada item leva ao capítulo que explica como fazer.', lead), Spacer(1, 5)]
    for t, c in [('Fiz o tour no perfil “Aprender com exemplos”', 'vio'), ('Criei o meu perfil e escolhi o modo, a cor e o estilo', 'org'), ('Informei o produto, o preço e a plataforma', 'cob'),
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
                         ('Ticket médio', 'O valor médio de cada venda aprovada.'),
                         ('Perfil', 'Um espaço só seu no painel, com suas campanhas, vendas e cores. Não tem senha.'),
                         ('Lançar gasto', 'Informar quanto você gastou no anúncio de uma campanha num dia, para o painel calcular o lucro.')])]
    s += [box('No painel, todo termo difícil tem um <b>?</b> ao lado. Clique nele para ler a explicação sem sair da tela.', 'dica'), Shot('term_pop', maxh=62 * mm)]

    # ---------- PERFIS E PRIMEIRO ACESSO ----------
    s += [PageBreak()] + chapter('acesso', 2, 'Perfis e primeiro acesso', 'Cada pessoa com o seu espaço, sem senha.', 'teal',
                                 ['Escolher ou criar um perfil', 'A tela de boas-vindas', 'Trocar, renomear e excluir perfis'])
    s += [P('Ao abrir o painel aparece a tela <b>Quem vai usar o Rastro?</b>. Cada perfil guarda as próprias campanhas, vendas, gastos e cores.', lead),
          Shot('picker', maxh=70 * mm), Spacer(1, 5),
          legend(['<b>Aprender com exemplos</b>: perfil com dados fictícios para treinar.', '<b>Criar novo perfil</b>: o seu espaço, que começa zerado.', '<b>Gerenciar perfis</b>: renomear ou excluir.']),
          KeepTogether([P('Criar o seu perfil', h2), Shot('newprofile', maxh=62 * mm), Spacer(1, 5),
          legend(['Digite seu nome (ou o nome da loja). Não pode repetir um que já existe.', 'Escolha a cor da plataforma. Ela vira também a cor do seu perfil.', '<b>Criar e entrar</b> abre o seu painel.'])])]
    s += [PageBreak(), P('Boas-vindas', h2), P('Na primeira vez em cada perfil aparece esta tela. Tudo pode ser mudado depois.', body),
          Shot('welcome', maxh=105 * mm), Spacer(1, 6),
          legend(['<b>Estou começando</b> (recomendado): modo simples, com explicações. Ao lado, <b>Já tenho experiência</b> abre o modo avançado.',
                  '<b>Cor da plataforma</b>: 8 cores, cada uma com um fundo claro que combina.',
                  '<b>Estilo</b>: Vibrante, Suave ou Branco (veja o capítulo 14).',
                  '<b>Tema</b>: automático, claro ou escuro.',
                  '<b>Tamanho da letra</b>: de Menor a Maior.',
                  '<b>Começar configuração guiada</b> abre o passo a passo.'], cols=2)]
    s += [KeepTogether([P('Trocar de perfil', h2), P('No alto do menu lateral fica o quadro do perfil com o botão <b>Trocar</b>. Ele volta para a lista de perfis.', body), Shot('picker2', maxh=62 * mm), Spacer(1, 5),
          legend(['O seu perfil, com quantas vendas já tem.', 'O perfil de exemplo continua disponível.', '<b>Gerenciar perfis</b>: renomear ou excluir. A exclusão pede duas confirmações.'])]),
          box('Os perfis ficam salvos <b>neste navegador</b>. Em outro computador, celular ou aba anônima, a lista começa só com o perfil de exemplo. Quem usar o mesmo computador verá a lista.', 'atenção')]

    # ---------- APRENDER COM EXEMPLOS ----------
    s += [PageBreak()] + chapter('exemplos', 3, 'Aprender com exemplos', 'Treine sem medo, com dados fictícios e um tour.', 'vio',
                                 ['O perfil de exemplo', 'O tour de 1 minuto', 'Como voltar ao seu perfil'])
    s += [P('O perfil <b>Aprender com exemplos</b> tem campanhas e vendas inventadas. Pause campanhas, simule vendas, mude tudo: nada disso afeta anúncios de verdade.', lead),
          Shot('demo_welcome', maxh=70 * mm), Spacer(1, 5),
          legend(['<b>Fazer o tour</b>: mostra cada parte da tela, uma de cada vez.', '<b>Explorar sozinho</b>: entra direto. O botão Ajuda explica cada página.']),
          P('O tour', h2), Shot('tour', maxh=95 * mm), Spacer(1, 5),
          legend(['O cartão do tour: diz o que é a parte destacada. Use <b>Próximo</b> e <b>Anterior</b>, ou as setas do teclado. <b>Sair do tour</b> encerra.'])]
    s += [KeepTogether([P('Mais adiante no tour', h3), Shot('tour2', maxh=95 * mm), Spacer(1, 5), legend(['Aqui o tour explica o quadro “O que fazer agora”, com as cores de cada campanha.'])]),
          box('O tour pode ser feito de novo quando quiser: pela faixa amarela do perfil de exemplo ou pela página <b>Ajuda</b>.', 'dica')]

    # ---------- CONFIGURAÇÃO GUIADA ----------
    s += [PageBreak()] + chapter('wizard', 4, 'Configuração guiada', '8 etapas que conferem tudo enquanto você preenche.', 'cob',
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
    s += [PageBreak()] + chapter('inicio', 5, 'Tela inicial (modo simples)', 'O que fazer agora, em linguagem simples.', 'grn',
                                 ['O quadro “O que fazer agora”', 'O que significam as cores', 'Os números com explicação'])
    s += [Shot('home_simple', maxh=100 * mm), Spacer(1, 6),
          legend(['O título diz em uma frase quanto você ganhou ou perdeu no período.', '<b>Aparência</b>: cores, estilo, tema e letra.', 'Troque entre <b>Simples</b> e <b>Avançado</b> quando quiser.', '<b>Configuração guiada</b>: volta ao passo a passo.',
                  'Faixa do perfil de exemplo, com o tour e o botão para trocar de perfil.', 'Cada campanha com uma cor, uma frase explicando o motivo e o botão com a ação recomendada.', 'O seu perfil e o botão <b>Trocar</b>.', 'Botão <b>Ajuda</b>: explica a tela em que você está.'], cols=2)]
    sem = Table([[P('<font color="white"><b>Verde</b><br/>Dando lucro. Dá para aumentar aos poucos.</font>', cell), P('<font color="white"><b>Amarelo</b><br/>No limite. Teste anúncios novos.</font>', cell),
                  P('<font color="white"><b>Vermelho</b><br/>Dando prejuízo. O recomendado é pausar.</font>', cell), P('<font color="white"><b>Cinza</b><br/>Sem dados ainda. Aguarde.</font>', cell)]], colWidths=[CW / 4] * 4)
    sem.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, 0), HexColor('#2b8a3e')), ('BACKGROUND', (1, 0), (1, 0), HexColor('#b06d00')), ('BACKGROUND', (2, 0), (2, 0), HexColor('#c8202f')),
                             ('BACKGROUND', (3, 0), (3, 0), HexColor('#5d6890')), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 8),
                             ('BOTTOMPADDING', (0, 0), (-1, -1), 9), ('LINEAFTER', (0, 0), (-2, 0), 2, colors.white), ('ROUNDEDCORNERS', [8, 8, 8, 8])]))
    sem2 = P('Quando aparece <b>Falta o gasto</b> (cinza), a campanha teve vendas, mas nenhum gasto foi lançado. Veja o capítulo 6.', small)
    s += [PageBreak(), P('O que as cores querem dizer', h2), sem, Spacer(1, 4), sem2, Spacer(1, 8), P('A comparação é sempre com o seu <b>limite por venda</b>: o que sobra de cada venda depois de taxas, impostos e custos.', body),
          KeepTogether([P('Os números, explicados', h2), Shot('kpis_simple', maxh=70 * mm), Spacer(1, 4),
          legend(['Cada quadro tem uma frase dizendo o que o número significa.', 'O <b>?</b> abre a explicação do termo.'])])]

    # ---------- SEUS DADOS ----------
    s += [PageBreak()] + chapter('dados', 6, 'Seus dados e o gasto', 'Como o seu perfil, que começa zerado, vai se enchendo.', 'org',
                                 ['De onde vêm as vendas', 'Lançar o gasto de cada campanha', 'Por que o gasto é importante'])
    s += [P('No seu perfil, as campanhas vêm da configuração guiada e as vendas chegam pela plataforma, pelo botão <b>Simular venda de teste</b> ou pela importação de planilha. O gasto com anúncio você lança no painel.', lead),
          Shot('home_user', maxh=82 * mm), Spacer(1, 5),
          legend(['O seu perfil, aberto.', 'O título resume o período.', 'Campanha com vendas e sem gasto: aparece <b>Falta o gasto</b>.', '<b>Lançar gasto</b> abre o formulário.'], cols=2)]
    s += [KeepTogether([P('Lançar gasto', h2), Shot('spend', maxh=62 * mm), Spacer(1, 5),
          legend(['O dia do gasto. Já vem com hoje.', 'Quanto gastou, em reais. Esse valor aparece no Gerenciador de Anúncios, na coluna “Valor usado”.', '<b>Salvar gasto</b>. Se já existir um gasto nesse dia, ele é substituído.'])]),
          box('Sem o gasto, o painel não consegue calcular o lucro, o ROAS nem o custo por venda. Lance o gasto de cada campanha uma vez por dia, de preferência no fim do dia. No modo avançado, o botão <b>Lançar gasto</b> também fica na tabela de Campanhas, onde dá para ver e apagar os gastos já lançados.', 'dica')]

    # ---------- AVANÇADO ----------
    s += [PageBreak()] + chapter('avancado', 7, 'Modo avançado', 'Todas as métricas, filtros e ferramentas.', 'mag',
                                 ['Filtros de período, produto, conta e pagamento', 'O gráfico diário', 'Para onde foi o dinheiro'])
    s += [Shot('home_adv', maxh=112 * mm), Spacer(1, 5),
          legend(['Filtros: período (inclusive personalizado), plataforma, produto, conta de anúncio e forma de pagamento.', '12 indicadores, cada um comparado com o período anterior.', 'Gráfico diário de faturamento, gasto e lucro.'])]
    s += [PageBreak(), KeepTogether([P('Gráfico, meta e WhatsApp', h2), Shot('chart', maxh=95 * mm), Spacer(1, 5),
          legend(['Barra colorida: faturamento. Barra cinza: gasto. Bolinha: lucro do dia.', 'Passe o mouse sobre um dia para ver os valores.', 'Meta de lucro do período.', '<b>Copiar resumo para WhatsApp</b>: monta a mensagem para o sócio ou cliente.'], cols=2)])]
    s += [KeepTogether([P('Melhores campanhas e para onde foi o dinheiro', h2), Shot('where', maxh=78 * mm), Spacer(1, 5),
          legend(['As cinco campanhas que mais lucraram no período.', 'Quanto do faturamento foi para anúncios, taxas, impostos, custos e lucro.'])])]

    # ---------- CAMPANHAS ----------
    s += [PageBreak()] + chapter('campanhas', 8, 'Campanhas', 'Comparar, pausar, mudar orçamento e duplicar.', 'org',
                                 ['Os três níveis: campanha, conjunto e anúncio', 'Mudar orçamento com um clique', 'A coluna Situação'])
    s += [Shot('camps', maxh=100 * mm), Spacer(1, 5),
          legend(['Nível: Campanhas, Conjuntos ou Anúncios.', 'Busca pelo nome.', 'Liga e desliga a campanha.', '<b>−</b> e <b>+</b> mudam o orçamento em 20%.', '<b>Situação</b>: verde, amarelo, vermelho ou cinza, com a explicação ao passar o mouse.', '<b>Duplicar</b> cria uma cópia pausada para testar. No seu perfil também aparece <b>Lançar gasto</b>.'], cols=2),
          box('Mude o orçamento aos poucos. Uma campanha precisa de alguns dias para “aprender” antes de você decidir.', 'dica'),
          box('Um produto de R$ 37 deixa cerca de R$ 31 depois da taxa. Se cada venda custa R$ 40 em anúncio, a campanha perde dinheiro em cada venda.', 'exemplo')]

    # ---------- VENDAS E PRODUTOS ----------
    s += [PageBreak()] + chapter('vendas', 9, 'Vendas e produtos', 'Cada pedido e o ranking dos seus produtos.', 'vio',
                                 ['Filtrar vendas por status', 'Importar uma planilha', 'Qual produto dá mais lucro'])
    s += [Shot('sales', maxh=84 * mm), Spacer(1, 5),
          legend(['Status: todas, aprovadas, pendentes, reembolsadas ou recusadas.', 'Busca por produto, campanha ou anúncio.', '<b>Copiar tabela</b> para colar no Excel ou Google Planilhas.', 'Cada status tem uma cor.'], cols=2),
          P('Importar suas vendas (CSV)', h3), P('Cole as linhas da sua planilha nesta ordem: data e hora, produto, plataforma, pagamento, status, valor e utm_campaign, separadas por ponto e vírgula.', body),
          codebox('2026-11-27 14:32;Ebook Receitas Fit;Kiwify;Pix;aprovada;37,00;[CBO] Receitas Fit | Frio | Advantage+|120210'),
          KeepTogether([P('Produtos', h2), Shot('prods', maxh=50 * mm), Spacer(1, 4), legend(['Ranking por lucro, com margem, ROAS e reembolsos de cada produto.'])])]

    # ---------- REGRAS ----------
    s += [PageBreak()] + chapter('regras', 10, 'Regras automáticas', 'O painel vigia suas campanhas por você.', 'teal',
                                 ['Como montar uma regra', 'Quando as regras agem', 'Onde ver o que elas fizeram'])
    s += [Shot('rules', maxh=95 * mm), Spacer(1, 5),
          legend(['Uma regra: <b>Se</b> [métrica] [período] <b>for</b> [maior/menor que] [valor] <b>então</b> [ação].', 'Liga e desliga a regra.', '<b>Verificar agora</b> roda todas as regras na hora.', '<b>Nova regra</b> cria uma linha para preencher.'], cols=2),
          box('As regras rodam a cada minuto enquanto a página está aberta e a cada venda nova. Cada regra age no máximo uma vez por dia em cada campanha.', 'dica'),
          box('Comece pelas regras de proteção (pausar). Só depois ligue as de escala (aumentar orçamento).', 'atenção')]

    # ---------- LINKS UTM ----------
    s += [PageBreak()] + chapter('links', 11, 'Links UTM', 'As etiquetas para Meta, Google e TikTok.', 'cob',
                                 ['Gerar as etiquetas de cada plataforma', 'Onde colar no anúncio', 'O código da página'])
    s += [Shot('links', maxh=100 * mm), Spacer(1, 5),
          legend(['Escolha Meta Ads, Google Ads ou TikTok Ads.', 'Copie as etiquetas para o campo “Parâmetros de URL” do anúncio.', 'Copie o código para o rodapé da sua página de vendas.']),
          P('As etiquetas do Meta ficam assim:', small),
          codebox('utm_source=FB&amp;utm_campaign={{campaign.name}}|{{campaign.id}}&amp;utm_medium={{adset.name}}|{{adset.id}}&amp;utm_content={{ad.name}}|{{ad.id}}&amp;utm_term={{placement}}'),
          box('Não apague as chaves {{ }}. É o Facebook que troca cada uma pelo nome real da campanha, do conjunto e do anúncio.', 'atenção')]

    # ---------- INTEGRAÇÕES ----------
    s += [PageBreak()] + chapter('integ', 12, 'Integrações', 'Ligar Kiwify, Hotmart, Eduzz ou outra plataforma.', 'mag',
                                 ['O endereço do webhook de cada plataforma', 'Venda de teste', 'Adicionar outra plataforma'])
    s += [Shot('integ', maxh=100 * mm), Spacer(1, 5),
          legend(['Um cartão para cada plataforma.', 'O endereço do webhook. Dá para trocar pelo seu e voltar ao gerado.', '<b>Enviar venda de teste</b> confere se a ligação está funcionando.']),
          PageBreak(), KeepTogether([P('Usar outra plataforma', h2), P('Vende em Braip, Monetizze, Perfect Pay, Ticto, Cakto ou checkout próprio? Cadastre a plataforma aqui.', body), Shot('addplat', maxh=80 * mm), Spacer(1, 5),
          legend(['Nome da plataforma (Braip, Monetizze, Ticto…).', 'Endereço do webhook, ou em branco para o painel gerar.', 'Taxa em % e taxa fixa por venda.', '<b>Adicionar plataforma</b>: ela passa a aparecer nos filtros e no lucro.'], cols=2)]),
          box('O endereço precisa começar com https://. Nunca cole senhas ou chaves secretas nesse campo.', 'atenção')]

    # ---------- CUSTOS ----------
    s += [PageBreak()] + chapter('custos', 13, 'Custos e impostos', 'Para o lucro do painel ser o lucro de verdade.', 'grn',
                                 ['Imposto e meta', 'Custo de cada produto e custos fixos', 'Painéis salvos'])
    s += [Shot('ajustes', maxh=100 * mm), Spacer(1, 5),
          legend(['Imposto sobre o faturamento e meta de lucro por dia.', 'Custo de cada produto por venda.', 'Custos fixos do mês (ferramentas, equipe). O painel divide por dia.', 'Painéis salvos: guarde filtros para separar produtos ou clientes.'], cols=2),
          codebox('Lucro = dinheiro que entrou - anúncios - impostos - custo dos produtos - custos de operação'),
          box('Faturamento bruto de R$ 1.100, líquido de R$ 1.000, anúncios R$ 600, imposto 6% (R$ 66), custo dos produtos R$ 40 e custos fixos R$ 15 no dia. Lucro = R$ 279.', 'exemplo')]
    s += [PageBreak(), P('Limpar dados de rastreamento', h2), P('No fim desta página fica a opção de apagar os dados do perfil aberto. Os outros perfis não são afetados.', body),
          Shot('danger', maxh=45 * mm), Spacer(1, 5), legend(['O que será apagado, e de qual perfil.', '<b>Limpar dados deste perfil</b> começa as duas etapas.']),
          Table([[Shot('clear1', width=CW / 2 - 4 * mm, maxh=70 * mm), Shot('clear2', width=CW / 2 - 4 * mm, maxh=70 * mm)]], colWidths=[CW / 2, CW / 2], style=[('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP')]),
          Spacer(1, 5), P('<b>Etapa 1</b> (à esquerda): mostra o que será apagado e o que continua salvo. <b>Etapa 2</b> (à direita): só libera o botão vermelho depois que você marca “Entendo que esses dados serão apagados para sempre”.', body),
          box('Continuam salvos: o nome do perfil, a aparência, os impostos, as plataformas e as regras. No perfil de exemplo, o botão <b>Restaurar os dados de exemplo</b> traz os dados fictícios de volta.', 'dica')]

    # ---------- APARÊNCIA E AJUDA ----------
    s += [PageBreak()] + chapter('aparencia', 14, 'Aparência e ajuda', 'Deixe o painel do seu jeito.', 'org',
                                 ['8 cores com fundo combinando', '3 estilos: Vibrante, Suave e Branco', 'Letra maior, tema escuro, ajuda e celular'])
    t = Table([[Shot('look', width=CW / 2 - 4 * mm, maxh=118 * mm), [P('O painel Aparência', h3), P('Abre pelo botão <b>Aparência</b> no topo ou por <b>Aparência e cores</b> no menu.', body),
               legend(['Tamanho da letra: Menor, Normal, Grande ou Maior.', 'Tema claro, escuro ou automático.', '<b>Cor da plataforma</b>: cada cor vem com um fundo claro que combina.', '<b>Estilo</b>: Vibrante, Suave ou Branco.', 'Alto contraste e som a cada venda aprovada.'])]]], colWidths=[CW / 2, CW / 2])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    s += [t, Spacer(1, 6)]
    t = Table([[Shot('side_colors', width=58 * mm, maxh=60 * mm), [P('Atalho no menu', h3), P('As mesmas opções ficam no rodapé do menu lateral:', body),
               legend(['As 8 cores: Oceano, Céu, Petróleo, Floresta, Violeta, Vinho, Terracota e Grafite. A bolinha mostra o fundo por fora e a cor principal no centro.', 'O <b>Estilo</b>.'])]]], colWidths=[64 * mm, CW - 64 * mm])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    s += [t]
    s += [PageBreak(), P('Os 3 estilos', h2), P('O estilo combina com qualquer uma das 8 cores. Abaixo, a cor Oceano nos três estilos.', body)]
    for st, txt in [('vibrante', '<b>Vibrante</b>: topo colorido e fundo claro combinando.'), ('suave', '<b>Suave</b>: tudo claro, com toques de cor nos botões, no menu e nos gráficos.'), ('branco', '<b>Branco</b>: tudo branco; a cor fica só nos botões, no item do menu e nos gráficos.')]:
        s += [KeepTogether([P(txt, body), Shot('style_' + st, maxh=66 * mm), Spacer(1, 8)])]
    s += [PageBreak(), P('Tema escuro com a cor Vinho', h2), Shot('dark_vinho', maxh=88 * mm), Spacer(1, 8)]
    t = Table([[Shot('help', width=CW / 2 - 4 * mm, maxh=95 * mm), [P('O botão Ajuda', h3), P('O botão redondo <b>Ajuda</b>, ao lado do menu, explica a tela em que você está, em poucos passos, e tem um botão para este guia.', body)]]], colWidths=[CW / 2, CW / 2])
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    s += [t]
    t = Table([[Shot('mobile', width=55 * mm, maxh=100 * mm), [P('No celular', h2), P('O painel se adapta à tela pequena: o menu vira uma faixa que rola para o lado, os filtros quebram em linhas e o assistente mostra só a etapa atual.', body),
                                                               box('Na tela pequena, deixe a letra em <b>Grande</b> e use o modo <b>Simples</b>.', 'dica', width=CW - 64 * mm, raw=True)]]], colWidths=[62 * mm, CW - 62 * mm])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0)]))
    s += [PageBreak(), t]

    # ---------- PROBLEMAS ----------
    s += [PageBreak()] + chapter('problemas', 15, 'Problemas comuns', 'O que fazer quando algo parece errado.', 'vio',
                                 ['As dúvidas mais frequentes', 'Onde corrigir cada uma', 'Como receber vendas reais'])
    s += [buttons(Button('Abrir o painel', url=URL, color=PAL['vio'][0]), Button('Voltar ao sumário', dest='sumario', color=COB)), Spacer(1, 8)]
    s += faq([('Muitas vendas aparecem como “Sem rastreio”', 'O código não está na página ou as etiquetas não foram coladas no anúncio. Refaça as etapas 5 e 6 da configuração guiada.'),
              ('O número de vendas é diferente do Facebook', 'Normal. O Facebook estima pelo pixel; o painel conta as vendas que a plataforma confirmou.'),
              ('Prejuízo quando filtro por Pix', 'O gasto com anúncios não é separado por forma de pagamento. Use esse filtro para ver quantidade e aprovação, não lucro.'),
                            ('Meu perfil sumiu', 'Os perfis ficam salvos no navegador. Em outro computador, celular ou aba anônima, a lista começa só com o perfil de exemplo. Use sempre o mesmo navegador.'),
              ('Quero voltar para a lista de perfis', 'Clique em <b>Trocar</b>, no quadro do perfil no alto do menu lateral.'),
              ('O lucro está vazio ou aparece “Falta o gasto”', 'Lance o gasto de cada campanha (capítulo 6). Sem o gasto, o painel não calcula lucro, ROAS nem custo por venda.'),
              ('As vendas reais não aparecem sozinhas', 'Nesta versão o painel ainda não recebe vendas pela internet. Para isso, ele precisa de um servidor que receba os webhooks e consulte a API de anúncios.')])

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
