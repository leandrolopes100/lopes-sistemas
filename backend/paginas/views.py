import json
import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.utils.safestring import mark_safe
from django.views.generic import TemplateView

from .conteudo import NEGOCIO, PERGUNTAS_FREQUENTES, dados_estruturados
from .forms import MensagemContatoForm
from .models import MensagemContato, Projeto, Tecnologia

logger = logging.getLogger(__name__)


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


def _avisar_por_email(mensagem):
    destino = getattr(settings, "CONTATO_DESTINO", "")
    if not destino or not getattr(settings, "EMAIL_HOST", ""):
        return
    try:
        send_mail(
            subject=f"[lopsystem] {mensagem.get_assunto_display()} — {mensagem.nome}",
            message=(
                f"Nome: {mensagem.nome}\n"
                f"E-mail: {mensagem.email}\n"
                f"Assunto: {mensagem.get_assunto_display()}\n\n"
                f"{mensagem.mensagem}\n"
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[destino],
            fail_silently=False,
        )
    except Exception:
        logger.exception("Falha ao enviar aviso da mensagem de contato %s", mensagem.pk)


def pagina_inicial(request):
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
        formulario = MensagemContatoForm(initial=_interesse_inicial(request.GET.get("projeto")))

    contexto = {
        "projetos": Projeto.objects.filter(ativo=True),
        "tecnologias": Tecnologia.objects.filter(ativo=True),
        "perguntas": PERGUNTAS_FREQUENTES,
        "formulario": formulario,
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
