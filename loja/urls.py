from django.urls import path

from . import views

app_name = "loja"

urlpatterns = [
    path("", views.home, name="home"),
    path("cardapio/", views.cardapio, name="cardapio"),
    path("carrinho/", views.ver_carrinho, name="carrinho"),
    path("carrinho/adicionar/<int:produto_id>/", views.adicionar_carrinho, name="adicionar_carrinho"),
    path("carrinho/atualizar/<int:produto_id>/", views.atualizar_carrinho, name="atualizar_carrinho"),
    path("carrinho/remover/<int:produto_id>/", views.remover_carrinho, name="remover_carrinho"),
    path("pedido/finalizar/", views.finalizar_pedido, name="finalizar_pedido"),
    path("pedido/<str:codigo>/", views.pedido_confirmado, name="pedido_confirmado"),
    path("acompanhar/", views.acompanhar_pedido, name="acompanhar"),
    path("sobre/", views.sobre, name="sobre"),
]
