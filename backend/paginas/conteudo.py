PERGUNTAS_FREQUENTES = [
    {
        "pergunta": "Quanto custa um sistema sob medida?",
        "resposta": (
            "O valor depende do tamanho do projeto e é combinado antes de começar. Depois do diagnóstico "
            "você recebe uma proposta com preço fechado. Não existe taxa por usuário nem cobrança extra "
            "depois que o sistema fica pronto."
        ),
    },
    {
        "pergunta": "Quanto tempo leva para o sistema ficar pronto?",
        "resposta": (
            "Depende do que o sistema precisa fazer. O prazo entra na proposta, junto com o preço, antes "
            "de eu começar a desenvolver."
        ),
    },
    {
        "pergunta": "Preciso entender de tecnologia para usar o sistema?",
        "resposta": (
            "Não. As telas são feitas para quem opera o negócio no dia a dia. Se surgir dúvida no uso, "
            "você fala direto comigo pelo WhatsApp."
        ),
    },
    {
        "pergunta": "Meu processo é muito específico. Você consegue atender?",
        "resposta": (
            "Consigo. Além dos sistemas que já tenho prontos, eu desenvolvo do zero quando o seu "
            "processo não se encaixa em nenhuma ferramenta do mercado."
        ),
    },
    {
        "pergunta": "E se eu precisar de um ajuste depois que o sistema estiver no ar?",
        "resposta": (
            "Pequenos ajustes entram no suporte. Melhorias maiores são orçadas à parte, e nada é "
            "alterado sem você aprovar antes."
        ),
    },
    {
        "pergunta": "Preciso abandonar as planilhas e o WhatsApp de uma vez?",
        "resposta": (
            "Não precisa ser uma virada de chave. A transição pode ser gradual, priorizando primeiro a "
            "parte da operação que mais está travando o seu negócio hoje."
        ),
    },
]

MUDANCAS_POR_SETOR = [
    {
        "setor": "Oficina mecânica",
        "antes": "Orçamento passado por telefone, cliente que some sem responder e ordem de serviço anotada no papel.",
        "depois": [
            "O orçamento vai pelo WhatsApp e o cliente aprova por um link.",
            "O cliente acompanha o andamento do carro pelo celular, sem precisar ligar.",
            "Você vê o lucro de cada ordem de serviço, já descontado o custo das peças.",
        ],
    },
    {
        "setor": "Locadora de veículos",
        "antes": "Contrato em planilha, carro parado sem ninguém perceber e cobrança feita de memória.",
        "depois": [
            "Contrato, caução e devolução registrados no mesmo lugar.",
            "A disponibilidade da frota aparece na hora, carro por carro.",
            "Agenda de cobranças e inadimplência separada por dias de atraso.",
        ],
    },
    {
        "setor": "Transportadora",
        "antes": "Checklist em papel que ninguém confere, avaria descoberta na estrada e diesel sem controle.",
        "depois": [
            "O motorista faz o checklist no celular, com foto, antes de sair.",
            "Quando aparece avaria, o gestor recebe um e-mail com as fotos.",
            "Consumo de cada caminhão em km/L e previsão de quantos dias o tanque ainda dura.",
        ],
    },
]

SISTEMAS_EM_PRODUCAO = [
    {"sistema": "Oficina Gest", "uso": "Ordens de serviço, orçamentos e estoque, em duas oficinas"},
    {"sistema": "FROTAINVEST", "uso": "Repasse a investidores de veículos de locadora"},
    {"sistema": "Aluga Fácil", "uso": "Contratos, cobrança e frota de locadora de veículos"},
]

NEGOCIO = {
    "nome": "lop.system — Sistemas de gestão sob medida, por Leandro Lopes",
    "descricao": (
        "Desenvolvimento de sistemas de gestão sob medida para transportadoras, oficinas mecânicas "
        "e locadoras de veículos."
    ),
    "site": "https://lopsystem.com.br",
    "email": "leandro10lopesbaln@gmail.com",
    "telefone": "+55-51-98335-5915",
    "areas": ["Porto Alegre — RS", "Brasil"],
    "redes": [
        "https://www.linkedin.com/in/leandro-lopes-b708b2150/",
        "https://www.instagram.com/leandro.lopes_10/",
    ],
}


def dados_estruturados():
    return [
        {
            "@context": "https://schema.org",
            "@type": "ProfessionalService",
            "name": NEGOCIO["nome"],
            "description": NEGOCIO["descricao"],
            "url": NEGOCIO["site"],
            "email": NEGOCIO["email"],
            "telephone": NEGOCIO["telefone"],
            "areaServed": NEGOCIO["areas"],
            "sameAs": NEGOCIO["redes"],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": item["pergunta"],
                    "acceptedAnswer": {"@type": "Answer", "text": item["resposta"]},
                }
                for item in PERGUNTAS_FREQUENTES
            ],
        },
    ]
