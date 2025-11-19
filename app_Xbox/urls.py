from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_xbox, name='inicio'),
    
    # PROVEEDORES
    path('proveedores/', views.ver_proveedores, name='ver_proveedores'),
    path('proveedores/agregar/', views.agregar_proveedor, name='agregar_proveedor'),
    path('proveedores/actualizar/<int:id>/', views.actualizar_proveedor, name='actualizar_proveedor'),
    path('proveedores/guardar/<int:id>/', views.realizar_actualizacion_proveedor, name='realizar_actualizacion_proveedor'),
    path('proveedores/borrar/<int:id>/', views.borrar_proveedor, name='borrar_proveedor'),

    # VIDEOJUEGOS
    path('videojuegos/', views.ver_videojuegos, name='ver_videojuegos'),
    path('videojuegos/agregar/', views.agregar_videojuego, name='agregar_videojuego'),
    path('videojuegos/actualizar/<int:id>/', views.actualizar_videojuego, name='actualizar_videojuego'),
    path('videojuegos/guardar/<int:id>/', views.realizar_actualizacion_videojuego, name='realizar_actualizacion_videojuego'),
    path('videojuegos/borrar/<int:id>/', views.borrar_videojuego, name='borrar_videojuego'),

    # CLIENTES
    path('clientes/', views.ver_clientes, name='ver_clientes'),
    path('clientes/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('clientes/actualizar/<int:id>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('clientes/guardar/<int:id>/', views.realizar_actualizacion_cliente, name='realizar_actualizacion_cliente'),
    path('clientes/borrar/<int:id>/', views.borrar_cliente, name='borrar_cliente'),
]