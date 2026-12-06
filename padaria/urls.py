from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Padaria Bom Grão — Administração"
admin.site.site_title = "Padaria Bom Grão"
admin.site.index_title = "Painel da padaria"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("loja.urls")),
]
