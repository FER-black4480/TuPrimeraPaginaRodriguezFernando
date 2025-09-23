from django.shortcuts import render, redirect
from .models import Cliente, Producto, Receta
from .forms import ClienteForm, ProductoForm, RecetaForm, BusquedaProductoForm
from django.db.models import Q

def home(request):
    return render(request, 'home.html')

def crear_cliente(request):
    form = ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'crear_cliente.html', {'form': form})

def crear_producto(request):
    form = ProductoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'crear_producto.html', {'form': form})

def crear_receta(request):
    form = RecetaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'crear_receta.html', {'form': form})

def ver_recetas(request):
    query = request.GET.get("q")
    if query:
        recetas = Receta.objects.filter(
            Q(nombre__icontains=query) |
            Q(descripcion__icontains=query) |
            Q(pasos__icontains=query) |
            Q(producto_principal__nombre__icontains=query)
        )
    else:
        recetas = Receta.objects.all()

    return render(request, "ver_recetas.html", {"recetas": recetas})

def buscar_producto(request):
    form = BusquedaProductoForm(request.GET or None)
    resultados = []

    if form.is_valid():
        consulta = form.cleaned_data['consulta']
        resultados = Producto.objects.filter(
            models.Q(nombre__icontains=consulta) |
            models.Q(tipo__icontains=consulta) |
            models.Q(ingredientes__icontains=consulta)
        )

    return render(request, 'buscar_producto.html', {'form': form, 'resultados': resultados})

