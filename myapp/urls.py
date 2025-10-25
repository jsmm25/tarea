# myapp/urls.py
from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', views.index, name='index'),
    path('', views.inicio, name='inicio'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('store/', views.store, name='store'),
    path('', views.inicio, name='inicio'),
    path('registro/', views.registro, name='registro'),
    path('lista_clientes/', views.lista_clientes, name='lista_clientes'),
    path('lista_reservas/', views.lista_reservas, name='lista_reservas'),
    path('hacer_reservacion/', views.hacer_reservacion, name='hacer_reservacion'),
    path('ver_reservas/', views.ver_reservas, name='ver_reservas'),
    path('login/', LoginView.as_view(template_name='myapp/login.html'), name='login'),  # Agregada la URL de inicio de sesión
    path('logout/', LogoutView.as_view(), name='logout'),  # Agregada la URL de cierre de sesión
    path('inicio2/', views.inicio2, name='inicio2'),
    # Otras rutas que puedas tener en tu aplicación...
]
