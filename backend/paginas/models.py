from django.db import models
from django.utils import timezone

from .imagens import reduzir_se_grande


class Indicador(models.Model):
    icone = models.CharField(max_length=50, help_text="Nome do ícone Material Symbols, ex: cloud_done")
    valor = models.CharField(max_length=20, help_text="Ex: 99.9%, 40%, 500+")
    rotulo = models.CharField(max_length=100)
    ordem = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordem"]
        verbose_name = "Indicador"
        verbose_name_plural = "Indicadores"

    def __str__(self):
        return f"{self.valor} — {self.rotulo}"


class Projeto(models.Model):
    categoria = models.CharField(max_length=50)
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    stack = models.CharField(max_length=150, blank=True, help_text="Ex: Django · PostgreSQL · Bootstrap")
    imagem = models.ImageField(upload_to="projetos/")
    texto_alternativo = models.CharField(max_length=255, blank=True)
    ordem = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordem"]
        verbose_name = "Projeto"
        verbose_name_plural = "Projetos"

    def __str__(self):
        return self.titulo

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.imagem:
            reduzir_se_grande(self.imagem.path)

    @property
    def mensagem_de_interesse(self):
        return (
            f'Olá, Leandro. Tenho interesse no sistema "{self.titulo}". '
            "Gostaria de entender como ele se aplica à minha operação."
        )


class Depoimento(models.Model):
    nome = models.CharField(max_length=100)
    cargo_empresa = models.CharField(max_length=150)
    texto = models.TextField()
    ordem = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordem"]
        verbose_name = "Depoimento"
        verbose_name_plural = "Depoimentos"

    def __str__(self):
        return self.nome


class AvaliacaoQuerySet(models.QuerySet):
    def publicadas(self):
        return self.filter(status=Avaliacao.STATUS_APROVADA)

    def resumo(self):
        return self.aggregate(media=models.Avg("nota"), total=models.Count("id"))


class Avaliacao(models.Model):
    STATUS_PENDENTE = "pendente"
    STATUS_APROVADA = "aprovada"
    STATUS_RECUSADA = "recusada"
    STATUS_ESCOLHAS = [
        (STATUS_PENDENTE, "Aguardando conferência"),
        (STATUS_APROVADA, "Publicada"),
        (STATUS_RECUSADA, "Recusada"),
    ]
    NOTA_ESCOLHAS = [(nota, f"{nota} de 5") for nota in range(5, 0, -1)]

    nome = models.CharField(max_length=80)
    cargo = models.CharField(max_length=80)
    empresa = models.CharField(max_length=100)
    projeto = models.ForeignKey(
        Projeto,
        on_delete=models.SET_NULL,
        null=True,
        related_name="avaliacoes",
        verbose_name="sistema utilizado",
    )
    nota = models.PositiveSmallIntegerField(choices=NOTA_ESCOLHAS)
    comentario = models.TextField("comentário", max_length=600)
    email = models.EmailField("e-mail", help_text="Não aparece no site. Serve para conferir a autoria.")
    autorizou_publicacao = models.BooleanField("autorizou a publicação", default=False)
    status = models.CharField(max_length=10, choices=STATUS_ESCOLHAS, default=STATUS_PENDENTE)
    destaque = models.BooleanField(default=False, help_text="Aparece em tamanho grande na página inicial.")
    criado_em = models.DateTimeField("enviada em", auto_now_add=True)
    publicado_em = models.DateTimeField("publicada em", null=True, blank=True)

    objects = AvaliacaoQuerySet.as_manager()

    class Meta:
        ordering = ["-destaque", "-publicado_em", "-criado_em"]
        verbose_name = "Avaliação"
        verbose_name_plural = "Avaliações"

    def __str__(self):
        return f"{self.nome} — {self.empresa} ({self.nota}/5)"

    def save(self, *args, **kwargs):
        if self.status == self.STATUS_APROVADA:
            self.publicado_em = self.publicado_em or timezone.now()
        else:
            self.publicado_em = None
            self.destaque = False
        super().save(*args, **kwargs)

    @property
    def estrelas(self):
        return [indice < self.nota for indice in range(5)]

    @property
    def assinatura(self):
        return f"{self.cargo} · {self.empresa}"


class Tecnologia(models.Model):
    nome = models.CharField(max_length=50)
    icone = models.CharField(max_length=50, help_text="Nome do ícone Material Symbols, ex: hub")
    grupo = models.CharField(
        max_length=30,
        blank=True,
        help_text="Agrupa a tecnologia na ficha de stack, ex: Linguagens, Infraestrutura",
    )
    ordem = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordem"]
        verbose_name = "Tecnologia"
        verbose_name_plural = "Tecnologias"

    def __str__(self):
        return self.nome


class MensagemContato(models.Model):
    ASSUNTO_NOVO_PROJETO = "novo_projeto"
    ASSUNTO_CONSULTORIA = "consultoria"
    ASSUNTO_MANUTENCAO = "manutencao"
    ASSUNTO_ESCOLHAS = [
        (ASSUNTO_NOVO_PROJETO, "Novo Projeto"),
        (ASSUNTO_CONSULTORIA, "Consultoria"),
        (ASSUNTO_MANUTENCAO, "Manutenção"),
    ]

    nome = models.CharField(max_length=100)
    email = models.EmailField()
    assunto = models.CharField(max_length=20, choices=ASSUNTO_ESCOLHAS, default=ASSUNTO_NOVO_PROJETO)
    mensagem = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)
    lida = models.BooleanField(default=False)

    class Meta:
        ordering = ["-criado_em"]
        verbose_name = "Mensagem de Contato"
        verbose_name_plural = "Mensagens de Contato"

    def __str__(self):
        return f"{self.nome} — {self.get_assunto_display()}"
