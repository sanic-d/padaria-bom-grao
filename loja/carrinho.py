"""Carrinho de compras guardado na sessão do navegador (não precisa de login)."""
from decimal import Decimal

from .models import Produto

CHAVE_SESSAO = "carrinho"


class Carrinho:
    def __init__(self, request):
        self.session = request.session
        self.itens = self.session.setdefault(CHAVE_SESSAO, {})

    def adicionar(self, produto, quantidade=1, substituir=False):
        chave = str(produto.id)
        atual = 0 if substituir else self.itens.get(chave, 0)
        nova = atual + quantidade
        if nova <= 0:
            self.itens.pop(chave, None)
        else:
            self.itens[chave] = min(nova, 99)
        self.salvar()

    def remover(self, produto):
        self.itens.pop(str(produto.id), None)
        self.salvar()

    def limpar(self):
        self.session[CHAVE_SESSAO] = {}
        self.itens = self.session[CHAVE_SESSAO]
        self.salvar()

    def salvar(self):
        self.session.modified = True

    def __iter__(self):
        produtos = Produto.objects.filter(id__in=self.itens.keys())
        for produto in produtos:
            quantidade = self.itens[str(produto.id)]
            yield {
                "produto": produto,
                "quantidade": quantidade,
                "subtotal": produto.preco * quantidade,
            }

    def __len__(self):
        return sum(self.itens.values())

    @property
    def total(self):
        return sum((item["subtotal"] for item in self), Decimal("0"))
