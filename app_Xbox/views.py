from django.shortcuts import render, redirect, get_object_or_404
from .models import Proveedor, Videojuego, Cliente

def inicio_xbox(request):
    return render(request, 'inicio.html')

# ==========================================
# SECCIÓN PROVEEDORES
# ==========================================
def ver_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'proveedor/ver_proveedores.html', {'proveedores': proveedores})

def agregar_proveedor(request):
    if request.method == 'POST':
        Proveedor.objects.create(
            nombre=request.POST.get('nombre'),
            contacto=request.POST.get('contacto'),
            telefono=request.POST.get('telefono'),
            email=request.POST.get('email'),
            direccion=request.POST.get('direccion'),
            activo=request.POST.get('activo') == 'on'
        )
        return redirect('ver_proveedores')
    return render(request, 'proveedor/agregar_proveedor.html')

def actualizar_proveedor(request, id):
    proveedor = get_object_or_404(Proveedor, pk=id)
    return render(request, 'proveedor/actualizar_proveedor.html', {'proveedor': proveedor})

def realizar_actualizacion_proveedor(request, id):
    if request.method == 'POST':
        p = get_object_or_404(Proveedor, pk=id)
        p.nombre = request.POST.get('nombre')
        p.contacto = request.POST.get('contacto')
        p.telefono = request.POST.get('telefono')
        p.email = request.POST.get('email')
        p.direccion = request.POST.get('direccion')
        p.activo = request.POST.get('activo') == 'on'
        p.save()
    return redirect('ver_proveedores')

def borrar_proveedor(request, id):
    get_object_or_404(Proveedor, pk=id).delete()
    return redirect('ver_proveedores')

# ==========================================
# SECCIÓN VIDEOJUEGOS
# ==========================================
def ver_videojuegos(request):
    videojuegos = Videojuego.objects.select_related('proveedor').all()
    return render(request, 'videojuego/ver_videojuegos.html', {'videojuegos': videojuegos})

def agregar_videojuego(request):
    proveedores = Proveedor.objects.filter(activo=True) # Solo proveedores activos
    if request.method == 'POST':
        proveedor_id = request.POST.get('proveedor')
        proveedor = get_object_or_404(Proveedor, pk=proveedor_id)
        Videojuego.objects.create(
            titulo=request.POST.get('titulo'),
            genero=request.POST.get('genero'),
            plataforma=request.POST.get('plataforma'),
            precio=request.POST.get('precio'),
            fecha_lanzamiento=request.POST.get('fecha_lanzamiento'),
            desarrollador=request.POST.get('desarrollador'),
            proveedor=proveedor
        )
        return redirect('ver_videojuegos')
    return render(request, 'videojuego/agregar_videojuego.html', {'proveedores': proveedores})

def actualizar_videojuego(request, id):
    videojuego = get_object_or_404(Videojuego, pk=id)
    proveedores = Proveedor.objects.filter(activo=True)
    return render(request, 'videojuego/actualizar_videojuego.html', {'videojuego': videojuego, 'proveedores': proveedores})

def realizar_actualizacion_videojuego(request, id):
    if request.method == 'POST':
        v = get_object_or_404(Videojuego, pk=id)
        v.titulo = request.POST.get('titulo')
        v.genero = request.POST.get('genero')
        v.plataforma = request.POST.get('plataforma')
        v.precio = request.POST.get('precio')
        v.fecha_lanzamiento = request.POST.get('fecha_lanzamiento')
        v.desarrollador = request.POST.get('desarrollador')
        v.proveedor_id = request.POST.get('proveedor')
        v.save()
    return redirect('ver_videojuegos')

def borrar_videojuego(request, id):
    get_object_or_404(Videojuego, pk=id).delete()
    return redirect('ver_videojuegos')

# ==========================================
# SECCIÓN CLIENTES
# ==========================================
def ver_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'cliente/ver_clientes.html', {'clientes': clientes})

def agregar_cliente(request):
    if request.method == 'POST':
        Cliente.objects.create(
            nombre=request.POST.get('nombre'),
            apellido=request.POST.get('apellido'),
            email=request.POST.get('email'),
            telefono=request.POST.get('telefono'),
            direccion=request.POST.get('direccion')
        )
        return redirect('ver_clientes')
    return render(request, 'cliente/agregar_cliente.html')

def actualizar_cliente(request, id):
    cliente = get_object_or_404(Cliente, pk=id)
    return render(request, 'cliente/actualizar_cliente.html', {'cliente': cliente})

def realizar_actualizacion_cliente(request, id):
    if request.method == 'POST':
        c = get_object_or_404(Cliente, pk=id)
        c.nombre = request.POST.get('nombre')
        c.apellido = request.POST.get('apellido')
        c.email = request.POST.get('email')
        c.telefono = request.POST.get('telefono')
        c.direccion = request.POST.get('direccion')
        c.save()
    return redirect('ver_clientes')

def borrar_cliente(request, id):
    get_object_or_404(Cliente, pk=id).delete()
    return redirect('ver_clientes')

