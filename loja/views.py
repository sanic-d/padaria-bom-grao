from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .carrinho import Carrinho
from .forms import AcompanharForm, PedidoForm
from .models import Categoria, ItemPedido, Pedido, Produto


def home(request):
    destaques = Produto.objects.filter(disponivel=True, destaque=True)[:6]
    return render(request, "loja/home.html", {"destaques": destaques})


def cardapio(request):
    categorias = Categoria.objects.all()
    produtos = Produto.objects.filter(disponivel=True).select_related("categoria")

    categoria_atual = request.GET.get("categoria", "")
    if categoria_atual:
        produtos = produtos.filter(categoria__slug=categoria_atual)

    busca = request.GET.get("q", "").strip()
    if busca:
        produtos = produtos.filter(Q(nome__icontains=busca) | Q(descricao__icontains=busca))

    return render(request, "loja/cardapio.html", {
        "categorias": categorias,
        "produtos": produtos,
        "categoria_atual": categoria_atual,
        "busca": busca,
    })


@require_POST
def adicionar_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id, disponivel=True)
    try:
        quantidade = max(1, int(request.POST.get("quantidade", 1)))
    except ValueError:
        quantidade = 1
    Carrinho(request).adicionar(produto, quantidade)
    messages.success(request, f"{produto.emoji} {produto.nome} adicionado ao carrinho.")
    proximo = request.POST.get("proximo", "")
    if proximo and url_has_allowed_host_and_scheme(proximo, allowed_hosts={request.get_host()}):
        return redirect(proximo)
    return redirect("loja:cardapio")


@require_POST
def atualizar_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    try:
        quantidade = int(request.POST.get("quantidade", 1))
    except ValueError:
        quantidade = 1
    Carrinho(request).adicionar(produto, quantidade, substituir=True)
    return redirect("loja:carrinho")


@require_POST
def remover_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    Carrinho(request).remover(produto)
    messages.info(request, f"{produto.nome} removido do carrinho.")
    return redirect("loja:carrinho")


def ver_carrinho(request):
    carrinho = Carrinho(request)
    return render(request, "loja/carrinho.html", {"itens": list(carrinho), "total": carrinho.total})


def finalizar_pedido(request):
    carrinho = Carrinho(request)
    if len(carrinho) == 0:
        messages.warning(request, "Seu carrinho está vazio.")
        return redirect("loja:cardapio")

    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                pedido = form.save()
                for item in carrinho:
                    ItemPedido.objects.create(
                        pedido=pedido,
                        produto=item["produto"],
                        quantidade=item["quantidade"],
                        preco_unitario=item["produto"].preco,
                    )
            carrinho.limpar()
            return redirect("loja:pedido_confirmado", codigo=pedido.codigo)
    else:
        form = PedidoForm()

    return render(request, "loja/finalizar.html", {
        "form": form,
        "itens": list(carrinho),
        "total": carrinho.total,
        "taxa_entrega": Pedido.TAXA_ENTREGA,
    })


def pedido_confirmado(request, codigo):
    pedido = get_object_or_404(Pedido, codigo=codigo)
    return render(request, "loja/pedido_confirmado.html", {"pedido": pedido})


def acompanhar_pedido(request):
    pedido = None
    nao_encontrado = False
    form = AcompanharForm(request.GET or None)
    if form.is_valid():
        pedido = Pedido.objects.filter(codigo=form.cleaned_data["codigo"]).first()
        nao_encontrado = pedido is None
    return render(request, "loja/acompanhar.html", {
        "form": form,
        "pedido": pedido,
        "nao_encontrado": nao_encontrado,
    })


def sobre(request):
    return render(request, "loja/sobre.html")
