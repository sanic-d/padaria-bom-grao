from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Pedido, Produto


class FluxoDePedidoTest(TestCase):
    def setUp(self):
        categoria = Categoria.objects.create(nome="Pães", slug="paes")
        self.pao = Produto.objects.create(
            categoria=categoria, nome="Pão francês", preco=Decimal("0.90"), destaque=True
        )

    def test_paginas_abrem(self):
        for nome in ["loja:home", "loja:cardapio", "loja:carrinho", "loja:acompanhar", "loja:sobre"]:
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200, nome)

    def test_pedido_completo(self):
        self.client.post(reverse("loja:adicionar_carrinho", args=[self.pao.id]), {"quantidade": 10})
        resposta = self.client.post(reverse("loja:finalizar_pedido"), {
            "nome_cliente": "Maria",
            "telefone": "61900000000",
            "tipo_entrega": Pedido.RETIRADA,
        })
        pedido = Pedido.objects.get()
        self.assertRedirects(resposta, reverse("loja:pedido_confirmado", args=[pedido.codigo]))
        self.assertEqual(pedido.total, Decimal("9.00"))

        acompanhar = self.client.get(reverse("loja:acompanhar"), {"codigo": pedido.codigo.lower()})
        self.assertContains(acompanhar, "Pedido recebido")

    def test_entrega_exige_endereco(self):
        self.client.post(reverse("loja:adicionar_carrinho", args=[self.pao.id]))
        resposta = self.client.post(reverse("loja:finalizar_pedido"), {
            "nome_cliente": "João",
            "telefone": "61900000000",
            "tipo_entrega": Pedido.ENTREGA,
        })
        self.assertContains(resposta, "Informe o endereço")
        self.assertFalse(Pedido.objects.exists())
