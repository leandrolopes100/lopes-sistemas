from django.db import migrations, models

AGRUPAMENTO = [
    ("Python", "Linguagens", 1),
    ("Java", "Linguagens", 2),
    ("JavaScript", "Linguagens", 3),
    ("Django", "Aplicação e dados", 4),
    ("APIs REST", "Aplicação e dados", 5),
    ("Bootstrap / Tailwind", "Aplicação e dados", 6),
    ("PostgreSQL", "Aplicação e dados", 7),
    ("Docker", "Infraestrutura", 8),
    ("Nginx", "Infraestrutura", 9),
    ("VPS / Linux", "Infraestrutura", 10),
]


def agrupar_tecnologias(apps, schema_editor):
    Tecnologia = apps.get_model("paginas", "Tecnologia")
    for nome, grupo, ordem in AGRUPAMENTO:
        Tecnologia.objects.filter(nome=nome).update(grupo=grupo, ordem=ordem)


def desagrupar_tecnologias(apps, schema_editor):
    Tecnologia = apps.get_model("paginas", "Tecnologia")
    Tecnologia.objects.update(grupo="")


class Migration(migrations.Migration):
    dependencies = [
        ("paginas", "0002_projeto_stack"),
    ]

    operations = [
        migrations.AddField(
            model_name="tecnologia",
            name="grupo",
            field=models.CharField(
                blank=True,
                help_text="Agrupa a tecnologia na ficha de stack, ex: Linguagens, Infraestrutura",
                max_length=30,
            ),
        ),
        migrations.RunPython(agrupar_tecnologias, desagrupar_tecnologias),
    ]
