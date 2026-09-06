PERGUNTAS_FREQUENTES = [
    {
        "pergunta": "Quanto custa um sistema sob medida?",
        "resposta": (
            "O valor depende do tamanho do projeto, mas é sempre combinado antes de começar — sem taxa "
            "por usuário e sem cobrança escondida depois de pronto. Você recebe uma proposta fechada logo "
            "após o diagnóstico inicial."
        ),
    },
    {
        "pergunta": "Quanto tempo leva para o sistema ficar pronto?",
        "resposta": (
            "Varia com a complexidade do que você precisa, mas o prazo é definido logo no início e "
            "combinado com clareza antes de começar o desenvolvimento — sem trâmite de meses parado "
            "esperando resposta."
        ),
    },
    {
        "pergunta": "Preciso entender de tecnologia para usar o sistema?",
        "resposta": (
            "Não. Cada tela é pensada para quem opera o negócio no dia a dia, não para quem programa. Se "
            "surgir qualquer dúvida no uso, o suporte é direto comigo — sem central de atendimento, sem "
            "protocolo."
        ),
    },
    {
        "pergunta": "Meu processo é muito específico — você consegue atender?",
        "resposta": (
            "Esse é justamente o ponto: além dos sistemas prontos, eu desenvolvo soluções adaptadas "
            "especialmente para o seu modelo de negócio. Se o seu processo não existe em nenhuma "
            "ferramenta do mercado, eu construo do zero, do jeito que sua operação realmente funciona."
        ),
    },
    {
        "pergunta": "E se eu precisar de um ajuste depois que o sistema estiver no ar?",
        "resposta": (
            "Ajustes fazem parte do pós-entrega. Pequenas mudanças ficam no suporte direto; melhorias "
            "maiores são orçadas separadamente, sempre combinadas com você antes de qualquer alteração."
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

NEGOCIO = {
    "nome": "Leandro — Desenvolvedor de Sistemas de Gestão",
    "descricao": (
        "Desenvolvimento de sistemas de gestão sob medida para transportadoras, oficinas mecânicas, "
        "locadoras de veículos e equipes de vendas."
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
