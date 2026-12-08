from django.contrib import admin
from django.utils import timezone

from .models import Avaliacao, Depoimento, Indicador, MensagemContato, Projeto, Tecnologia


@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ["nome", "empresa", "projeto", "nota", "status", "destaque", "criado_em"]
    list_editable = ["destaque"]
    list_filter = ["status", "nota", "projeto"]
    search_fields = ["nome", "empresa", "cargo", "email", "comentario"]
    list_select_related = ["projeto"]
    readonly_fields = ["email", "autorizou_publicacao", "criado_em", "publicado_em"]
    fields = [
        "status",
        "destaque",
        ("nome", "cargo", "empresa"),
        "projeto",
        "nota",
        "comentario",
        "email",
        "autorizou_publicacao",
        ("criado_em", "publicado_em"),
    ]
    actions = ["aprovar", "recusar"]

    @admin.action(description="Publicar avaliações selecionadas")
    def aprovar(self, request, queryset):
        total = queryset.exclude(status=Avaliacao.STATUS_APROVADA).update(
            status=Avaliacao.STATUS_APROVADA, publicado_em=timezone.now()
        )
        self.message_user(request, f"{total} avaliação(ões) publicada(s).")

    @admin.action(description="Recusar avaliações selecionadas")
    def recusar(self, request, queryset):
        total = queryset.update(status=Avaliacao.STATUS_RECUSADA, publicado_em=None, destaque=False)
        self.message_user(request, f"{total} avaliação(ões) recusada(s).")


@admin.register(Indicador)
class IndicadorAdmin(admin.ModelAdmin):
    list_display = ["rotulo", "valor", "icone", "ordem", "ativo"]
    list_editable = ["ordem", "ativo"]
    ordering = ["ordem"]


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ["titulo", "categoria", "ordem", "ativo"]
    list_editable = ["ordem", "ativo"]
    list_filter = ["categoria", "ativo"]
    search_fields = ["titulo", "categoria", "descricao"]
    ordering = ["ordem"]


@admin.register(Depoimento)
class DepoimentoAdmin(admin.ModelAdmin):
    list_display = ["nome", "cargo_empresa", "ordem", "ativo"]
    list_editable = ["ordem", "ativo"]
    search_fields = ["nome", "cargo_empresa"]
    ordering = ["ordem"]


@admin.register(Tecnologia)
class TecnologiaAdmin(admin.ModelAdmin):
    list_display = ["nome", "icone", "ordem", "ativo"]
    list_editable = ["ordem", "ativo"]
    ordering = ["ordem"]


@admin.register(MensagemContato)
class MensagemContatoAdmin(admin.ModelAdmin):
    list_display = ["nome", "email", "assunto", "criado_em", "lida"]
    list_editable = ["lida"]
    list_filter = ["assunto", "lida", "criado_em"]
    search_fields = ["nome", "email", "mensagem"]
    readonly_fields = ["nome", "email", "assunto", "mensagem", "criado_em"]
    ordering = ["-criado_em"]
