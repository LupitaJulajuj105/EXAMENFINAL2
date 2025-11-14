from django.contrib import admin
from .models import Categoria, Producto
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','descripcion')
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id','nombre','precio','stock','categoria','creado')
    list_filter = ('categoria',)
    search_fields = ('nombre','descripcion')
