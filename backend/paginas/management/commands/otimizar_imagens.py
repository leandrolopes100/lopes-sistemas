from pathlib import Path

from django.core.management.base import BaseCommand

from paginas.imagens import LARGURA_MAXIMA, reduzir_se_grande
from paginas.models import Projeto


class Command(BaseCommand):
    help = (
        "Reduz as imagens de portfólio acima da largura máxima. "
        "Sem --aplicar, apenas informa o que seria alterado."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--aplicar",
            action="store_true",
            help="Grava as imagens reduzidas por cima das originais.",
        )

    def handle(self, *args, **opcoes):
        aplicar = opcoes["aplicar"]
        total_antes = total_depois = 0

        for projeto in Projeto.objects.exclude(imagem=""):
            caminho = Path(projeto.imagem.path)
            if not caminho.exists():
                self.stdout.write(self.style.WARNING(f"ausente: {projeto.imagem.name}"))
                continue

            antes = caminho.stat().st_size
            total_antes += antes

            if not aplicar:
                from PIL import Image

                with Image.open(caminho) as imagem:
                    largura = imagem.width
                situacao = "reduzir" if largura > LARGURA_MAXIMA else "manter "
                self.stdout.write(f"{situacao} {antes / 1024:8.0f} KB  {largura}px  {projeto.imagem.name}")
                total_depois += antes
                continue

            if reduzir_se_grande(caminho):
                depois = caminho.stat().st_size
                self.stdout.write(
                    self.style.SUCCESS(
                        f"reduzida {antes / 1024:8.0f} KB -> {depois / 1024:.0f} KB  {projeto.imagem.name}"
                    )
                )
            else:
                depois = antes
                self.stdout.write(f"mantida  {antes / 1024:8.0f} KB  {projeto.imagem.name}")
            total_depois += depois

        resumo = f"total {total_antes / 1024 / 1024:.2f} MB -> {total_depois / 1024 / 1024:.2f} MB"
        if aplicar:
            self.stdout.write(self.style.SUCCESS(resumo))
        else:
            self.stdout.write(f"{resumo} (simulação — use --aplicar para gravar)")
