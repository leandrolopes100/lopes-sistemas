import shutil
import tempfile

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Avaliacao, Projeto

GIF_1PX = (
    b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00\x00\x00\x00"
    b",\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
)


MIDIA_TEMPORARIA = tempfile.mkdtemp()


@override_settings(EMAIL_HOST="", MEDIA_ROOT=MIDIA_TEMPORARIA)
class AvaliacaoTestes(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MIDIA_TEMPORARIA, ignore_errors=True)

    @classmethod
    def setUpTestData(cls):
        cls.projeto = Projeto.objects.create(
            categoria="Locadora",
            titulo="Aluga Fácil",
            descricao="Gestão de locadora",
            imagem=SimpleUploadedFile("teste.gif", GIF_1PX, content_type="image/gif"),
        )

    def dados_validos(self, **extras):
        dados = {
            "nome": "Rafael",
            "cargo": "Gestor",
            "empresa": "R2 Rent",
            "projeto": self.projeto.pk,
            "nota": 5,
            "comentario": "O controle de contratos ficou todo em um lugar só.",
            "email": "rafael@r2rent.com.br",
            "autorizou_publicacao": "on",
        }
        dados.update(extras)
        return dados

    def criar(self, **extras):
        campos = {
            "nome": "Rafael",
            "cargo": "Gestor",
            "empresa": "R2 Rent",
            "projeto": self.projeto,
            "nota": 5,
            "comentario": "O controle de contratos ficou todo em um lugar só.",
            "email": "rafael@r2rent.com.br",
            "autorizou_publicacao": True,
        }
        campos.update(extras)
        return Avaliacao.objects.create(**campos)

    def test_envio_valido_fica_pendente_e_redireciona(self):
        resposta = self.client.post(reverse("paginas:avaliar"), self.dados_validos())
        self.assertRedirects(resposta, reverse("paginas:avaliar") + "?enviada=1")
        avaliacao = Avaliacao.objects.get()
        self.assertEqual(avaliacao.status, Avaliacao.STATUS_PENDENTE)
        self.assertIsNone(avaliacao.publicado_em)
        self.assertTrue(avaliacao.autorizou_publicacao)

    def test_honeypot_nao_grava(self):
        self.client.post(reverse("paginas:avaliar"), self.dados_validos(site="http://spam"))
        self.assertFalse(Avaliacao.objects.exists())

    def test_validacoes(self):
        casos = {
            "nota": {"nota": 7},
            "comentario": {"comentario": "Muito bom"},
            "autorizou_publicacao": {"autorizou_publicacao": ""},
            "projeto": {"projeto": ""},
        }
        for campo, extras in casos.items():
            with self.subTest(campo=campo):
                resposta = self.client.post(reverse("paginas:avaliar"), self.dados_validos(**extras))
                self.assertEqual(resposta.status_code, 200)
                self.assertIn(campo, resposta.context["formulario"].errors)
        self.assertFalse(Avaliacao.objects.exists())

    def test_sistema_inativo_nao_e_aceito(self):
        self.projeto.ativo = False
        self.projeto.save()
        resposta = self.client.post(reverse("paginas:avaliar"), self.dados_validos())
        self.assertIn("projeto", resposta.context["formulario"].errors)

    def test_link_pre_seleciona_sistema(self):
        resposta = self.client.get(reverse("paginas:avaliar"), {"sistema": self.projeto.pk})
        self.assertEqual(resposta.context["formulario"].initial, {"projeto": str(self.projeto.pk)})
        for invalido in ["abc", "9999", ""]:
            resposta = self.client.get(reverse("paginas:avaliar"), {"sistema": invalido})
            self.assertEqual(resposta.context["formulario"].initial, {})

    def test_pagina_avaliar_nao_indexada(self):
        resposta = self.client.get(reverse("paginas:avaliar"))
        self.assertContains(resposta, 'content="noindex, nofollow"')

    def test_home_so_mostra_aprovadas(self):
        self.criar(nome="Pendente")
        self.criar(nome="Recusada", status=Avaliacao.STATUS_RECUSADA)
        resposta = self.client.get(reverse("paginas:inicio"))
        self.assertNotContains(resposta, 'id="avaliacoes"')
        self.assertNotContains(resposta, 'href="#avaliacoes"')

        self.criar(nome="Aprovada", status=Avaliacao.STATUS_APROVADA, nota=4)
        resposta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(resposta, 'id="avaliacoes"')
        self.assertContains(resposta, "Aprovada")
        self.assertNotContains(resposta, "Pendente")
        self.assertNotContains(resposta, "rafael@r2rent.com.br")
        self.assertContains(resposta, 'font-medium text-stamp">Aluga Fácil</p>')
        self.assertContains(resposta, "1 avaliação")

    def test_destaque_e_resumo(self):
        self.criar(nome="Comum", status=Avaliacao.STATUS_APROVADA, nota=4)
        self.criar(nome="Destaque", status=Avaliacao.STATUS_APROVADA, nota=5, destaque=True)
        resposta = self.client.get(reverse("paginas:inicio"))
        self.assertEqual(resposta.context["avaliacao_destaque"].nome, "Destaque")
        self.assertEqual([a.nome for a in resposta.context["avaliacoes"]], ["Comum"])
        self.assertContains(resposta, "4,5")
        self.assertContains(resposta, "2 avaliações")

    def test_save_sincroniza_publicacao(self):
        avaliacao = self.criar(destaque=True)
        self.assertIsNone(avaliacao.publicado_em)
        self.assertFalse(avaliacao.destaque)

        avaliacao.status = Avaliacao.STATUS_APROVADA
        avaliacao.save()
        publicada_em = avaliacao.publicado_em
        self.assertIsNotNone(publicada_em)
        avaliacao.save()
        self.assertEqual(avaliacao.publicado_em, publicada_em)

    def test_acoes_do_admin(self):
        avaliacao = self.criar()
        usuario = get_user_model().objects.create_superuser("adm", "adm@x.com", "senha-de-teste-123")
        self.client.force_login(usuario)
        url = reverse("admin:paginas_avaliacao_changelist")

        self.client.post(url, {"action": "aprovar", "_selected_action": [avaliacao.pk]})
        avaliacao.refresh_from_db()
        self.assertEqual(avaliacao.status, Avaliacao.STATUS_APROVADA)
        self.assertIsNotNone(avaliacao.publicado_em)

        self.client.post(url, {"action": "recusar", "_selected_action": [avaliacao.pk]})
        avaliacao.refresh_from_db()
        self.assertEqual(avaliacao.status, Avaliacao.STATUS_RECUSADA)
        self.assertIsNone(avaliacao.publicado_em)



@override_settings(MEDIA_ROOT=MIDIA_TEMPORARIA)
class SistemasEmProducaoTestes(TestCase):
    def test_home_mostra_sistemas_sem_enderecos(self):
        resposta = self.client.get(reverse("paginas:inicio"))
        self.assertContains(resposta, "FROTAINVEST")
        self.assertNotContains(resposta, 'id="entregas"')
        self.assertContains(resposta, 'id="dia-a-dia"')
        self.assertContains(resposta, "O orçamento vai pelo WhatsApp e o cliente aprova por um link.")
        for endereco in ["oficinagest.com.br", "r2rent.com.br", "alugafacil.lopsystem.com.br"]:
            self.assertNotContains(resposta, endereco)
