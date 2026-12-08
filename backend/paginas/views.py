import json
import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.utils.safestring import mark_safe
from django.views.generic import TemplateView

from .conteudo import (
    MUDANCAS_POR_SETOR,
    NEGOCIO,
    PERGUNTAS_FREQUENTES,
    SISTEMAS_EM_PRODUCAO,
    dados_estruturados,
)
from .forms import AvaliacaoForm, MensagemContatoForm
from .models import Avaliacao, MensagemContato, Projeto

logger = logging.getLogger(__name__)

LIMITE_AVALIACOES_NA_HOME = 5


def _interesse_inicial(projeto_id):
    if not projeto_id or not projeto_id.isdigit():
        return {}
    projeto = Projeto.objects.filter(ativo=True, pk=projeto_id).first()
    if not projeto:
        return {}
    return {
        "assunto": MensagemContato.ASSUNTO_NOVO_PROJETO,
        "mensagem": projeto.mensagem_de_interesse,
    }


def _enviar_aviso(assunto, corpo, referencia):
    destino = getattr(settings, "CONTATO_DESTINO", "")
    if not destino or not getattr(settings, "EMAIL_HOST", ""):
        return
    try:
        send_mail(
            subject=assunto,
            message=corpo,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[destino],
            fail_silently=False,
        )
    except Exception:
        logger.exception("Falha ao enviar aviso de %s", referencia)


def _avisar_por_email(mensagem):
    _enviar_aviso(
        f"[lopsystem] {mensagem.get_assunto_display()} — {mensagem.nome}",
        (
            f"Nome: {mensagem.nome}\n"
            f"E-mail: {mensagem.email}\n"
            f"Assunto: {mensagem.get_assunto_display()}\n\n"
            f"{mensagem.mensagem}\n"
        ),
        f"mensagem de contato {mensagem.pk}",
    )


def _avisar_nova_avaliacao(avaliacao):
    _enviar_aviso(
        f"[lopsystem] Nova avaliação — {avaliacao.nome} ({avaliacao.empresa}) {avaliacao.nota}/5",
        (
            f"{avaliacao.nome} — {avaliacao.assinatura}\n"
            f"E-mail: {avaliacao.email}\n"
            f"Sistema: {avaliacao.projeto}\n"
            f"Nota: {avaliacao.nota}/5\n\n"
            f"{avaliacao.comentario}\n\n"
            "Ela só aparece no site depois de aprovada no painel."
        ),
        f"avaliação {avaliacao.pk}",
    )


def _sistema_inicial(sistema_id):
    if sistema_id and sistema_id.isdigit() and Projeto.objects.filter(ativo=True, pk=sistema_id).exists():
        return {"projeto": sistema_id}
    return {}


def avaliar(request):
    if request.method == "POST":
        formulario = AvaliacaoForm(request.POST)
        if formulario.is_valid():
            if not formulario.parece_robo():
                _avisar_nova_avaliacao(formulario.save())
            return redirect(f"{request.path}?enviada=1")
        messages.error(request, "Verifique os campos destacados e tente novamente.")
    else:
        formulario = AvaliacaoForm(initial=_sistema_inicial(request.GET.get("sistema")))

    return render(
        request,
        "paginas/avaliar.html",
        {"formulario": formulario, "enviada": request.GET.get("enviada") == "1"},
    )


def pagina_inicial(request):
    interesse = {}
    if request.method == "POST":
        formulario = MensagemContatoForm(request.POST)
        if formulario.is_valid():
            if formulario.parece_robo():
                return redirect(f"{request.path}#contact")
            mensagem = formulario.save()
            _avisar_por_email(mensagem)
            messages.success(request, "Mensagem enviada com sucesso! Em breve entraremos em contato.")
            return redirect(f"{request.path}#contact")
        messages.error(request, "Verifique os campos do formulário e tente novamente.")
    else:
        interesse = _interesse_inicial(request.GET.get("projeto"))
        formulario = MensagemContatoForm(initial=interesse)

    publicadas = Avaliacao.objects.publicadas()
    avaliacoes = list(publicadas.select_related("projeto")[:LIMITE_AVALIACOES_NA_HOME])

    contexto = {
        "projetos": Projeto.objects.filter(ativo=True),
        "avaliacao_destaque": avaliacoes[0] if avaliacoes else None,
        "avaliacoes": avaliacoes[1:],
        "resumo_avaliacoes": publicadas.resumo() if avaliacoes else None,
        "perguntas": PERGUNTAS_FREQUENTES,
        "sistemas_em_producao": SISTEMAS_EM_PRODUCAO,
        "mudancas_por_setor": MUDANCAS_POR_SETOR,
        "formulario": formulario,
        "campos_preenchidos": list(interesse),
        "dados_estruturados": mark_safe(
            json.dumps(dados_estruturados(), ensure_ascii=False).replace("<", "\u003c")
        ),
    }
    return render(request, "paginas/home.html", contexto)


class RobotsView(TemplateView):
    template_name = "robots.txt"
    content_type = "text/plain"

    def get_context_data(self, **kwargs):
        return super().get_context_data(site=NEGOCIO["site"], **kwargs)


class SitemapView(TemplateView):
    template_name = "sitemap.xml"
    content_type = "application/xml"

    def get_context_data(self, **kwargs):
        return super().get_context_data(site=NEGOCIO["site"], **kwargs)
