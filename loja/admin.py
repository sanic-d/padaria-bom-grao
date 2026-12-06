from django.contrib import admin

from .models import Categoria, ItemPedido, Pedido, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "slug", "ordem"]
    list_editable = ["ordem"]
    prepopulated_fields = {"slug": ["nome"]}


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["emoji", "nome", "categoria", "preco", "unidade", "disponivel", "destaque"]
    list_display_links = ["nome"]
    list_editable = ["preco", "disponivel", "destaque"]
    list_filter = ["categoria", "disponivel", "destaque"]
    search_fields = ["nome", "descricao"]


class ItemPedidoInline(admin.TabularInline):
    model = ItemPedido
    extra = 0
    readonly_fields = ["subtotal"]


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ["codigo", "nome_cliente", "telefone", "tipo_entrega", "horario", "status", "total", "criado_em"]
    list_editable = ["status"]
    list_filter = ["status", "tipo_entrega", "criado_em"]
    search_fields = ["codigo", "nome_cliente", "telefone"]
    readonly_fields = ["codigo", "criado_em", "subtotal", "taxa_entrega", "total"]
    inlines = [ItemPedidoInline]
