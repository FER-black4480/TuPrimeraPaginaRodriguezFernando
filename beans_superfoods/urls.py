from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cliente/', views.crear_cliente, name='crear_cliente'),
    path('producto/', views.crear_producto, name='crear_producto'),
    path('buscar/', views.buscar_producto, name='buscar_producto'),
    path('receta/', views.crear_receta, name='crear_receta'),
    path('ver_recetas/', views.ver_recetas, name='ver_recetas'),
]

