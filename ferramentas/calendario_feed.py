"""Calendário do feed até o lançamento (11/01/2027).

Feed = benefícios, sem número da contagem (vale também depois do lançamento).
Contagem no feed só nos marcos: 30 dias, 7 dias, véspera e dia do lançamento.
Texto entre *asteriscos* sai em laranja.
"""

CTA_CONSTROI = "Entre pelo link da bio"
CTA_DEPOSITO = "Seja parceiro: link da bio"

CALENDARIO = [
    dict(data="2026-12-11", publico="Quem constrói", tema="O que é a Turma Fundadora", slides=[
        dict(tipo="capa", olho="TURMA FUNDADORA", titulo="O que é a *Turma Fundadora*?",
             texto="As primeiras pessoas a usar o Smart Prumo em Assis.",
             itens=["Aviso assim que abrir, em 11/01", "Ajuda para montar a primeira lista", "Primeiras cotações de Assis", "Grátis e sem compromisso"],
             cta=CTA_CONSTROI),
    ], legenda="""Você já ouviu a gente falar da Turma Fundadora. Mas o que é? 🧡
São as primeiras pessoas a usar o Smart Prumo em Assis. Quem entra recebe o aviso assim que abrir, pode montar a primeira lista com a nossa ajuda e está entre os primeiros a receber propostas dos depósitos da região.
É grátis e sem compromisso. Entre pelo link da bio.
#Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2026-12-12", publico="Quem constrói", tema="Marco: falta um mês", slides=[
        dict(tipo="marco", n=30, titulo="Falta um mês!",
             texto="Em 11/01 o Smart Prumo abre em Assis. Entre na Turma Fundadora e receba o aviso primeiro.",
             cta=CTA_CONSTROI),
    ], legenda="""Falta um mês! 🗓️
Em 11 de janeiro o Smart Prumo abre em Assis: você monta a lista de material uma vez só e recebe propostas dos depósitos da região.
Quem entra na Turma Fundadora recebe o aviso primeiro. Link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2026-12-13", publico="Quem constrói", tema="Domingo: lista a qualquer hora e obra organizada", slides=[
        dict(tipo="capa", olho="DOMINGO DE CHURRASCO", titulo="Lembrou do material *no meio do churrasco*?",
             texto="Cimento, areia, aquele piso que faltou… e a loja só abre amanhã."),
        dict(tipo="capa", olho="A QUALQUER HORA", titulo="Mande a lista *na hora*, até no domingo",
             itens=["Plataforma aberta 24 horas", "Direto do celular, de onde estiver", "Os depósitos recebem a lista pronta"]),
        dict(tipo="capa", olho="E AÍ VEM A DÚVIDA…", titulo="Quanto eu *já gastei* nessa obra?",
             texto="Nota na gaveta, caderneta perdida, conta de cabeça no fim do mês."),
        dict(tipo="capa", olho="COM O SMART PRUMO", titulo="Tudo *organizado* num lugar só",
             texto="Sem caderneta e sem papel para guardar.",
             itens=["O que você pediu", "De qual depósito comprou", "Quanto pagou em cada compra"], cta=CTA_CONSTROI),
    ], legenda="""Domingo, churrasco com a família… e do nada vem a lembrança: “faltou o material da obra!” 🍖
Com o Smart Prumo você não precisa esperar segunda-feira: manda a lista na hora, pelo celular, a plataforma fica aberta 24 horas.
E aquela dúvida de “quanto eu já gastei nessa obra?” também fica para trás: o que você pediu, de quem comprou e quanto pagou fica tudo organizado num lugar só. Sem caderneta, sem papel guardado.
Arrasta para ver. 👉 Lançamento em 11/01 em Assis, link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #Domingo #SmartPrumo"""),

    dict(data="2026-12-14",publico="Depósitos", tema="Clientes com obra de verdade", slides=[
        dict(tipo="capa", olho="PARA DEPÓSITOS", titulo="Clientes com *obra de verdade*",
             texto="Quem manda a lista já sabe o que precisa e está pronto para comprar.",
             itens=["Pedido com material, quantidade e local", "Responda pelo celular", "Sem custo na fase de lançamento"],
             cta=CTA_DEPOSITO),
    ], legenda="""Dono de depósito: quanto tempo você gasta com orçamento que nunca vira venda? 🤔
No Smart Prumo, o pedido chega com a lista pronta (material, quantidade e local da obra), de quem já está pronto para comprar. É só mandar sua proposta pelo celular.
Depósitos fundadores começam sem custo na fase de lançamento. Seja parceiro pelo link da bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #DepositoDeConstrucao #MaterialDeConstrucao #SmartPrumo"""),

    dict(data="2026-12-16", publico="Quem constrói", tema="Jeito antigo x jeito Smart Prumo", slides=[
        dict(tipo="capa", olho="ANTES × AGORA", titulo="Cotar material *não precisa* ser tão cansativo",
             texto="Arraste e veja a diferença."),
        dict(tipo="comparar", titulo="Pedir orçamento",
             antes=["Repetir a lista para cada loja", "Ligar, mandar mensagem, ir até lá", "Esperar o “vou ver e te retorno”"],
             agora=["Uma lista, enviada uma vez", "As propostas chegam até você", "Tudo pelo celular"]),
        dict(tipo="comparar", titulo="Escolher",
             antes=["Orçamentos espalhados no papel e no WhatsApp", "Prazo de entrega só depois de fechar", "Comparar só o preço"],
             agora=["Todas as propostas na mesma tela", "Prazo de entrega antes de fechar", "Preço, prazo, frete e pagamento juntos"]),
        dict(tipo="capa", olho="LANÇAMENTO 11/01 EM ASSIS", titulo="Mais tempo para a *obra*",
             texto="Menos tempo atrás de orçamento. Grátis para quem constrói.", cta=CTA_CONSTROI),
    ], legenda="""Quem já reformou sabe: o orçamento cansa mais que a obra. 😅
Repetir a lista em cada loja, ligar, mandar mensagem, esperar o “vou ver e te retorno”…
Com o Smart Prumo você manda uma lista só e as propostas chegam até você, todas na mesma tela.
Arrasta para ver o antes e o agora. 👉 Lançamento em 11/01 em Assis, link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Reforma #Construcao #MaterialDeConstrucao #SmartPrumo"""),

    dict(data="2026-12-18", publico="Quem constrói", tema="Grátis para quem constrói", slides=[
        dict(tipo="capa", olho="PARA QUEM CONSTRÓI", titulo="*Grátis* para quem constrói",
             texto="Montar a lista e receber propostas dos depósitos não custa nada.",
             itens=["Monte sua lista", "Receba propostas", "Compare e decida"], cta=CTA_CONSTROI),
    ], legenda="""Pergunta que sempre aparece: quanto custa? 💸
Para quem constrói ou reforma, nada. Montar a lista e receber as propostas dos depósitos é grátis.
Você compara com calma e só fecha se quiser.
Lançamento em 11/01 em Assis. Entre na Turma Fundadora pelo link da bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2026-12-21", publico="Quem constrói", tema="Preço, prazo e pagamento lado a lado", slides=[
        dict(tipo="capa", olho="COMPARE ANTES DE FECHAR", titulo="Preço, prazo e pagamento *lado a lado*",
             texto="Veja como cada depósito recebe e quando entrega, antes de decidir.",
             itens=["Preço total da lista", "Prazo de entrega", "Pix, cartão ou a prazo", "Frete"], cta=CTA_CONSTROI),
    ], legenda="""O mais barato nem sempre é o melhor negócio. 👀
Na obra, prazo de entrega, frete e forma de pagamento pesam tanto quanto o preço.
No Smart Prumo você vê tudo isso lado a lado, de cada depósito, antes de fechar.
Lançamento em 11/01 em Assis. Link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #MaterialDeConstrucao #SmartPrumo"""),

    dict(data="2026-12-23", publico="Depósitos", tema="Por que ser depósito fundador", slides=[
        dict(tipo="capa", olho="PARA DEPÓSITOS", titulo="Por que ser um *depósito fundador*",
             texto="Os primeiros parceiros do Smart Prumo em Assis."),
        dict(tipo="lista", titulo="O que você ganha", itens=[
            ("Sem custo no lançamento", "Depósitos fundadores começam sem pagar nada."),
            ("Pedidos com lista pronta", "Material, quantidade e local da obra."),
            ("Mais visibilidade", "Seu depósito aparece para quem está construindo agora."),
        ]),
        dict(tipo="lista", titulo="Como é na prática", itens=[
            ("Cadastro feito junto com você", "Em 15 minutos seu depósito está pronto."),
            ("Responda pelo celular", "Sem sistema complicado."),
            ("Um novo canal de vendas", "Além do balcão e do WhatsApp."),
        ]),
        dict(tipo="capa", olho="LANÇAMENTO 11/01 EM ASSIS", titulo="Seu depósito no *lançamento*",
             texto="Os primeiros parceiros ajudam a definir como a plataforma vai funcionar.", cta=CTA_DEPOSITO),
    ], legenda="""Tem depósito de material em Assis ou região? Esse post é para você. 🏗️
Os depósitos fundadores começam sem custo, recebem pedidos com a lista pronta e respondem pelo celular. O cadastro é feito junto com você, em uns 15 minutos.
Arrasta para ver tudo. 👉 Seja parceiro pelo link da bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #DepositoDeConstrucao #MaterialDeConstrucao #SmartPrumo"""),

    dict(data="2026-12-25", publico="Quem constrói", tema="Natal: mais tempo para o que importa", slides=[
        dict(tipo="capa", olho="FELIZ NATAL", titulo="Mais tempo para *o que importa*",
             texto="Menos tempo atrás de orçamento, mais tempo com a família. Feliz Natal da equipe Smart Prumo."),
    ], legenda="""Feliz Natal! 🎄
Que sobre menos tempo correndo atrás de orçamento e mais tempo com quem a gente ama.
Um abraço da equipe Smart Prumo para todas as famílias de Assis e região.
Smart Prumo: conectamos quem constrói com quem fornece.
#FelizNatal #Assis #SmartPrumo"""),

    dict(data="2026-12-28", publico="Quem constrói", tema="Serve para reforma pequena", slides=[
        dict(tipo="capa", olho="PARA QUEM CONSTRÓI", titulo="Serve para *reforma pequena* também",
             texto="Do banheiro novo à casa inteira: se tem lista de material, tem cotação.",
             itens=["Reforma de banheiro ou cozinha", "Ampliação ou muro", "Casa do zero"], cta=CTA_CONSTROI),
    ], legenda="""“Ah, mas minha obra é pequena…” Serve também! 🛁
Banheiro novo, cozinha, muro, ampliação ou a casa inteira: se tem lista de material, dá para receber propostas dos depósitos de Assis e região.
Lançamento em 11/01. Entre na Turma Fundadora pelo link da bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Reforma #Construcao #SmartPrumo"""),

    dict(data="2026-12-30", publico="Quem constrói", tema="Monte a lista com seu pedreiro", slides=[
        dict(tipo="capa", olho="DICA DE OBRA", titulo="Monte a lista com *seu pedreiro*",
             texto="Quem toca a obra ajuda a lista a sair certa da primeira vez. E quem está na Turma Fundadora pode montar a primeira lista com a nossa ajuda.",
             cta=CTA_CONSTROI),
    ], legenda="""Dica de quem entende de obra: monte a lista de material junto com seu pedreiro. 👷
Ele sabe o que vai precisar e na quantidade certa, e você evita compra repetida e material sobrando.
Quem está na Turma Fundadora ainda pode montar a primeira lista com a nossa ajuda. Link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #Pedreiro #SmartPrumo"""),

    dict(data="2027-01-01", publico="Quem constrói", tema="Feliz 2027: o ano da sua obra", slides=[
        dict(tipo="capa", olho="FELIZ 2027", titulo="2027 é o ano da *sua obra*?",
             texto="Comece com a lista pronta. Em 11/01 o Smart Prumo abre em Assis.", cta=CTA_CONSTROI),
    ], legenda="""Feliz 2027! 🎉
Se este é o ano da sua obra ou da sua reforma, comece com o pé direito: lista pronta e propostas dos depósitos da região, sem ir de loja em loja.
Daqui a 10 dias o Smart Prumo abre em Assis. Link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#FelizAnoNovo #Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2027-01-04", publico="Quem constrói", tema="Marco: falta uma semana", slides=[
        dict(tipo="marco", n=7, titulo="Falta uma semana!",
             texto="Quem está na Turma Fundadora recebe o aviso assim que abrir.", cta=CTA_CONSTROI),
    ], legenda="""Falta uma semana! ⏳
Em 11/01 o Smart Prumo abre em Assis. Quem está na Turma Fundadora recebe o aviso assim que abrir e já pode mandar a primeira lista.
Ainda não entrou? Link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2027-01-06", publico="Quem constrói", tema="Perguntas frequentes", slides=[
        dict(tipo="capa", olho="PERGUNTAS FREQUENTES", titulo="Tire suas *dúvidas*",
             texto="O que mais perguntam sobre o Smart Prumo."),
        dict(tipo="faq", pares=[
            ("Quanto custa para quem constrói?", "Nada. Montar a lista e receber propostas é grátis."),
            ("Sou obrigado a fechar?", "Não. Recebeu as propostas e não gostou? Você não é obrigado a fechar."),
        ]),
        dict(tipo="faq", pares=[
            ("Quais depósitos participam?", "Depósitos de Assis e região, lojas daqui que conhecem quem constrói aqui."),
            ("Serve para obra pequena?", "Sim. Do banheiro novo à casa inteira."),
        ]),
        dict(tipo="faq", pares=[
            ("Quando começa?", "Em 11 de janeiro de 2027, em Assis."),
            ("Tenho depósito. Como participo?", "Pelo link da bio. O cadastro é feito junto com você."),
        ]),
        dict(tipo="capa", olho="LANÇAMENTO 11/01 EM ASSIS", titulo="Ficou alguma *dúvida*?",
             texto="Manda nos comentários ou no direct. A gente responde.", cta=CTA_CONSTROI),
    ], legenda="""Separamos as perguntas que mais chegam para a gente. 🙋
Quanto custa, se é obrigado a fechar, quais depósitos participam, se serve para obra pequena… Arrasta para ver as respostas. 👉
Ficou alguma dúvida? Comenta aqui que a gente responde.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2027-01-08", publico="Quem constrói", tema="Feito para Assis", slides=[
        dict(tipo="capa", olho="DE ASSIS PARA ASSIS", titulo="Feito para *Assis*",
             texto="Começamos pela nossa cidade, com depósitos daqui e gente que conhece quem constrói aqui.",
             cta=CTA_CONSTROI),
    ], legenda="""O Smart Prumo nasceu aqui. 📍
Começamos por Assis porque é a nossa cidade: depósitos daqui, gente que conhece quem constrói aqui.
Faltam 3 dias para o lançamento. Entre na Turma Fundadora pelo link da bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #AssisSP #Construcao #SmartPrumo"""),

    dict(data="2027-01-10", publico="Quem constrói", tema="Marco: é amanhã", slides=[
        dict(tipo="marco", n=1, titulo="É amanhã!",
             texto="Amanhã o Smart Prumo abre em Assis. Entre na Turma Fundadora hoje.", cta=CTA_CONSTROI),
    ], legenda="""É amanhã! 🚀
Amanhã, 11/01, o Smart Prumo abre em Assis. Entre hoje na Turma Fundadora e seja dos primeiros a mandar a lista.
Link na bio.
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #SmartPrumo"""),

    dict(data="2027-01-11", publico="Quem constrói", tema="Marco: chegou o dia", slides=[
        dict(tipo="marco", n=0, titulo="Chegou o dia!",
             texto="O Smart Prumo está aberto em Assis. Monte sua lista e receba propostas.", cta=CTA_CONSTROI),
    ], legenda="""Chegou o dia! 🎉
O Smart Prumo está aberto em Assis. Monte sua lista de material e receba propostas dos depósitos da região, tudo na mesma tela.
Obrigado a todo mundo que acompanhou a contagem. Link na bio!
Smart Prumo: conectamos quem constrói com quem fornece.
#Assis #Construcao #Reforma #MaterialDeConstrucao #SmartPrumo"""),
]
