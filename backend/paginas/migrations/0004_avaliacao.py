import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('paginas', '0003_tecnologia_grupo'),
    ]

    operations = [
        migrations.CreateModel(
            name='Avaliacao',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=80)),
                ('cargo', models.CharField(max_length=80)),
                ('empresa', models.CharField(max_length=100)),
                ('nota', models.PositiveSmallIntegerField(choices=[(5, '5 de 5'), (4, '4 de 5'), (3, '3 de 5'), (2, '2 de 5'), (1, '1 de 5')])),
                ('comentario', models.TextField(max_length=600, verbose_name='comentário')),
                ('email', models.EmailField(help_text='Não aparece no site. Serve para conferir a autoria.', max_length=254, verbose_name='e-mail')),
                ('autorizou_publicacao', models.BooleanField(default=False, verbose_name='autorizou a publicação')),
                ('status', models.CharField(choices=[('pendente', 'Aguardando conferência'), ('aprovada', 'Publicada'), ('recusada', 'Recusada')], default='pendente', max_length=10)),
                ('destaque', models.BooleanField(default=False, help_text='Aparece em tamanho grande na página inicial.')),
                ('criado_em', models.DateTimeField(auto_now_add=True, verbose_name='enviada em')),
                ('publicado_em', models.DateTimeField(blank=True, null=True, verbose_name='publicada em')),
                ('projeto', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='avaliacoes', to='paginas.projeto', verbose_name='sistema utilizado')),
            ],
            options={
                'verbose_name': 'Avaliação',
                'verbose_name_plural': 'Avaliações',
                'ordering': ['-destaque', '-publicado_em', '-criado_em'],
            },
        ),
    ]
