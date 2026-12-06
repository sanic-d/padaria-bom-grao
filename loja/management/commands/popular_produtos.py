from decimal import Decimal

from django.core.management.base import BaseCommand

from loja.models import Categoria, Produto

DADOS = [
    ("Pães", "paes", [
        ("Pão francês", "Crocante por fora e macio por dentro, saindo do forno a cada hora.", "0.90", "unidade", "🥖", True),
        ("Pão de forma integral", "Feito com farinha integral e grãos.", "12.50", "pacote", "🍞", False),
        ("Pão de queijo", "Receita mineira com queijo canastra.", "2.50", "unidade", "🧀", True),
        ("Croissant", "Massa folhada amanteigada.", "7.00", "unidade", "🥐", True),
    ]),
    ("Doces e bolos", "doces-e-bolos", [
        ("Bolo de cenoura com chocolate", "Fatia generosa com cobertura de brigadeiro.", "8.00", "fatia", "🍰", True),
        ("Sonho de creme", "Recheado com creme de baunilha.", "6.50", "unidade", "🍩", False),
        ("Rosca de coco", "Rosca doce com coco ralado.", "18.00", "unidade", "🥯", False),
    ]),
    ("Salgados", "salgados", [
        ("Coxinha de frango", "Frango desfiado com catupiry.", "7.50", "unidade", "🍗", True),
        ("Esfirra de carne", "Massa leve com recheio temperado.", "6.00", "unidade", "🥟", False),
        ("Misto quente", "Pão de forma, presunto e queijo na chapa.", "9.00", "unidade", "🥪", False),
    ]),
    ("Bebidas", "bebidas", [
        ("Café coado", "Café 100% arábica.", "4.00", "copo", "☕", False),
        ("Suco de laranja", "Natural, feito na hora.", "8.00", "copo 400 ml", "🍊", True),
    ]),
]


class Command(BaseCommand):
    help = "Cadastra categorias e produtos de exemplo da padaria."

    def handle(self, *args, **options):
        criados = 0
        for ordem, (nome_cat, slug, produtos) in enumerate(DADOS):
            categoria, _ = Categoria.objects.update_or_create(
                slug=slug, defaults={"nome": nome_cat, "ordem": ordem}
            )
            for nome, descricao, preco, unidade, emoji, destaque in produtos:
                _, novo = Produto.objects.update_or_create(
                    nome=nome,
                    defaults={
                        "categoria": categoria,
                        "descricao": descricao,
                        "preco": Decimal(preco),
                        "unidade": unidade,
                        "emoji": emoji,
                        "destaque": destaque,
                        "disponivel": True,
                    },
                )
                criados += int(novo)
        self.stdout.write(self.style.SUCCESS(f"Pronto! {criados} produtos novos cadastrados."))
