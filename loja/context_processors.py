from .carrinho import Carrinho


def carrinho(request):
    """Disponibiliza a quantidade de itens do carrinho em todas as páginas."""
    return {"carrinho_qtd": len(Carrinho(request))}
