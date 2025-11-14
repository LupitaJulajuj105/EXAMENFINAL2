from django.urls import path
from . import views
urlpatterns = [
    path('categorias/', views.categorias_list, name='categorias_list'),
    path('categorias/nuevo/', views.categoria_create, name='categoria_create'),
    path('categorias/editar/<int:pk>/', views.categoria_edit, name='categoria_edit'),
    path('productos/', views.productos_list, name='productos_list'),
    path('productos/nuevo/', views.producto_create, name='producto_create'),
    path('productos/editar/<int:pk>/', views.producto_edit, name='producto_edit'),
    path('creditos/', views.creditos, name='creditos'),
]
