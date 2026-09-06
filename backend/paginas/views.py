from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import MensagemContatoForm
from .models import Indicador, MensagemContato, Projeto, Tecnologia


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


def pagina_inicial(request):
    if request.method == "POST":
        formulario = MensagemContatoForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Mensagem enviada com sucesso! Em breve entraremos em contato.")
            return redirect(f"{request.path}#contact")
        messages.error(request, "Verifique os campos do formulário e tente novamente.")
    else:
        formulario = MensagemContatoForm(initial=_interesse_inicial(request.GET.get("projeto")))

    contexto = {
        "indicadores": Indicador.objects.filter(ativo=True),
        "projetos": Projeto.objects.filter(ativo=True),
        "tecnologias": Tecnologia.objects.filter(ativo=True),
        "formulario": formulario,
    }
    return render(request, "paginas/home.html", contexto)
