from django import forms

from .models import Avaliacao, MensagemContato, Projeto

CLASSE_CAMPO = (
    "w-full bg-surface-muted border border-line rounded text-ink placeholder-ink-faint "
    "font-sans text-body-sm px-3.5 py-3 focus:border-stamp focus:ring-2 focus:ring-stamp/20 "
    "outline-none transition-[border-color,box-shadow] duration-150 ease-out"
)


class FormularioComArmadilha(forms.ModelForm):
    """O campo `site` é uma armadilha: fica escondido e só robô preenche."""

    error_css_class = "campo-com-erro"

    site = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off", "aria-hidden": "true"}),
    )

    def parece_robo(self):
        return bool(self.cleaned_data.get("site"))

    def add_error(self, field, error):
        super().add_error(field, error)
        if field in self.fields:
            self.fields[field].widget.attrs.update(
                {"aria-invalid": "true", "aria-describedby": f"erro-{field}"}
            )


class MensagemContatoForm(FormularioComArmadilha):
    class Meta:
        model = MensagemContato
        fields = ["nome", "email", "assunto", "mensagem"]
        widgets = {
            "nome": forms.TextInput(
                attrs={"placeholder": "Seu nome", "class": CLASSE_CAMPO, "autocomplete": "name"}
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "seu@email.com", "class": CLASSE_CAMPO, "autocomplete": "email"}
            ),
            "assunto": forms.Select(attrs={"class": CLASSE_CAMPO}),
            "mensagem": forms.Textarea(
                attrs={
                    "placeholder": "Como posso ajudar seu negócio?",
                    "rows": 4,
                    "class": CLASSE_CAMPO + " resize-y",
                }
            ),
        }


class AvaliacaoForm(FormularioComArmadilha):
    TAMANHO_MINIMO_COMENTARIO = 20

    autorizou_publicacao = forms.BooleanField(
        required=True,
        label="Autorizo a publicação do meu nome, cargo, empresa e comentário no site.",
        error_messages={"required": "Para publicar a avaliação, precisamos da sua autorização."},
        widget=forms.CheckboxInput(
            attrs={"class": "mt-0.5 rounded-sm border-line text-stamp focus:ring-stamp/30"}
        ),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["projeto"].queryset = Projeto.objects.filter(ativo=True)
        self.fields["projeto"].required = True
        self.fields["projeto"].empty_label = "Selecione o sistema"
        self.fields["projeto"].label = "Sistema que você usa"
        self.fields["nota"].choices = Avaliacao.NOTA_ESCOLHAS
        self.fields["nota"].error_messages["required"] = "Escolha uma nota de 1 a 5."

    def clean_comentario(self):
        comentario = self.cleaned_data["comentario"].strip()
        if len(comentario) < self.TAMANHO_MINIMO_COMENTARIO:
            raise forms.ValidationError(
                f"Conte um pouco mais — pelo menos {self.TAMANHO_MINIMO_COMENTARIO} caracteres."
            )
        return comentario

    class Meta:
        model = Avaliacao
        fields = ["nome", "cargo", "empresa", "projeto", "nota", "comentario", "email", "autorizou_publicacao"]
        widgets = {
            "nome": forms.TextInput(
                attrs={"placeholder": "Ex.: Rafael", "class": CLASSE_CAMPO, "autocomplete": "given-name"}
            ),
            "cargo": forms.TextInput(
                attrs={"placeholder": "Ex.: Gestor", "class": CLASSE_CAMPO, "autocomplete": "organization-title"}
            ),
            "empresa": forms.TextInput(
                attrs={"placeholder": "Ex.: R2 Rent", "class": CLASSE_CAMPO, "autocomplete": "organization"}
            ),
            "projeto": forms.Select(attrs={"class": CLASSE_CAMPO}),
            "nota": forms.RadioSelect(attrs={"class": "sr-only peer"}),
            "comentario": forms.Textarea(
                attrs={
                    "placeholder": "Como o sistema mudou a rotina da sua empresa?",
                    "rows": 5,
                    "maxlength": 600,
                    "class": CLASSE_CAMPO + " resize-y",
                }
            ),
            "email": forms.EmailInput(
                attrs={"placeholder": "seu@empresa.com.br", "class": CLASSE_CAMPO, "autocomplete": "email"}
            ),
        }
