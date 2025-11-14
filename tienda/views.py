from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm
# Categorias
def categorias_list(request):
    categorias = Categoria.objects.all()
    return render(request, 'categorias_list.html', {'categorias': categorias})
def categoria_create(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categorias_list')
    else:
        form = CategoriaForm()
    return render(request, 'categorias_form.html', {'form': form})
def categoria_edit(request, pk):
    cat = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=cat)
        if form.is_valid():
            form.save()
            return redirect('categorias_list')
    else:
        form = CategoriaForm(instance=cat)
    return render(request, 'categorias_form.html', {'form': form})
# Productos
def productos_list(request):
    productos = Producto.objects.select_related('categoria').all()
    return render(request, 'productos_list.html', {'productos': productos})
def producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('productos_list')
    else:
        form = ProductoForm()
    return render(request, 'productos_form.html', {'form': form})
def producto_edit(request, pk):
    prod = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=prod)
        if form.is_valid():
            form.save()
            return redirect('productos_list')
    else:
        form = ProductoForm(instance=prod)
    return render(request, 'productos_form.html', {'form': form})
# Creditos
def creditos(request):
    creator = {
       
        'correo': 'tu.email@ejemplo.com',
        'descripcion': 'Diseño y desarrollo del sitio para examen final.',
    }
    return render(request, 'creditos.html', {'creator': creator})
