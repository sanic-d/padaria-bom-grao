import uuid
from decimal import Decimal

from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=60)
    slug = models.SlugField(unique=True)
    ordem = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordem", "nome"]
        verbose_name = "categoria"
        verbose_name_plural = "categorias"

    def __str__(self):
        return self.nome


class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="produtos")
    nome = models.CharField(max_length=100)
    descricao = models.TextField("descrição", blank=True)
    preco = models.DecimalField("preço", max_digits=8, decimal_places=2)
    unidade = models.CharField(max_length=20, default="unidade", help_text="Ex.: unidade, kg, fatia")
    emoji = models.CharField(max_length=8, default="🍞", help_text="Ícone exibido no cardápio")
    disponivel = models.BooleanField("disponível", default=True)
    destaque = models.BooleanField(default=False, help_text="Aparece na página inicial")

    class Meta:
        ordering = ["categoria__ordem", "nome"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return self.nome


def gerar_codigo():
    return uuid.uuid4().hex[:6].upper()


class Pedido(models.Model):
    RETIRADA = "RETIRADA"
    ENTREGA = "ENTREGA"
    TIPOS_ENTREGA = [
        (RETIRADA, "Retirar na padaria"),
        (ENTREGA, "Entrega em casa"),
    ]

    RECEBIDO = "RECEBIDO"
    PREPARO = "PREPARO"
    PRONTO = "PRONTO"
    FINALIZADO = "FINALIZADO"
    CANCELADO = "CANCELADO"
    STATUS = [
        (RECEBIDO, "Recebido"),
        (PREPARO, "Em preparo"),
        (PRONTO, "Pronto / saiu para entrega"),
        (FINALIZADO, "Finalizado"),
        (CANCELADO, "Cancelado"),
    ]
    ORDEM_STATUS = [RECEBIDO, PREPARO, PRONTO, FINALIZADO]

    TAXA_ENTREGA = Decimal("5.00")

    codigo = models.CharField("código", max_length=6, unique=True, default=gerar_codigo, editable=False)
    nome_cliente = models.CharField("nome", max_length=100)
    telefone = models.CharField(max_length=20)
    tipo_entrega = models.CharField("como quer receber", max_length=10, choices=TIPOS_ENTREGA, default=RETIRADA)
    endereco = models.CharField("endereço", max_length=200, blank=True)
    horario = models.TimeField("horário desejado", null=True, blank=True)
    observacoes = models.TextField("observações", blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default=RECEBIDO)
    criado_em = models.DateTimeField("feito em", auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]
        verbose_name = "pedido"
        verbose_name_plural = "pedidos"

    def __str__(self):
        return f"Pedido {self.codigo} — {self.nome_cliente}"

    @property
    def subtotal(self):
        return sum((item.subtotal for item in self.itens.all()), Decimal("0"))

    @property
    def taxa_entrega(self):
        return self.TAXA_ENTREGA if self.tipo_entrega == self.ENTREGA else Decimal("0")

    @property
    def total(self):
        return self.subtotal + self.taxa_entrega

    def etapas(self):
        """Lista de etapas para a linha do tempo de acompanhamento."""
        if self.status == self.CANCELADO:
            return []
        retirada = self.tipo_entrega == self.RETIRADA
        nomes = {
            self.RECEBIDO: "Pedido recebido",
            self.PREPARO: "Em preparo",
            self.PRONTO: "Pronto para retirada" if retirada else "Saiu para entrega",
            self.FINALIZADO: "Retirado" if retirada else "Entregue",
        }
        atual = self.ORDEM_STATUS.index(self.status)
        return [
            {"nome": nomes[s], "feito": i <= atual, "atual": i == atual}
            for i, s in enumerate(self.ORDEM_STATUS)
        ]


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="itens")
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField(default=1)
    preco_unitario = models.DecimalField("preço unitário", max_digits=8, decimal_places=2)

    class Meta:
        verbose_name = "item do pedido"
        verbose_name_plural = "itens do pedido"

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"

    @property
    def subtotal(self):
        return self.preco_unitario * self.quantidade
