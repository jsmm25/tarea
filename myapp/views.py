# myapp/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .forms import RegistroForm, ReservacionForm
from .models import Cliente, Reserva
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist

def inicio(request):
    return render(request, 'myapp/inicio.html')

def inicio2(request):
    return render(request, 'myapp/inicio2.html')

def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'myapp/lista_clientes.html', {'clientes': clientes})

def lista_reservas(request):
    reservas = Reserva.objects.all()
    return render(request, 'myapp/lista_reservas.html', {'reservas': reservas})

def index(request):
    return render(request, 'myapp/index.html')

def about(request):
    return render(request, 'myapp/about.html')

def products(request):
    return render(request, 'myapp/products.html')

def store(request):
    return render(request, 'myapp/store.html')

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            Cliente.objects.create(user=user, nombre=user.username, correo=user.email)
            messages.success(request, '¡Registro exitoso! Bienvenido.')
            return redirect('login')
        else:
            error_messages = form.errors.as_text()
            messages.error(request, f'Error en el registro: {error_messages}')
    else:
        form = RegistroForm()

    return render(request, 'myapp/registro.html', {'form': form})

@login_required
def hacer_reservacion(request):
    try:
        # Intenta obtener el cliente actualmente autenticado
        cliente_actual = request.user.cliente
    except ObjectDoesNotExist:
        # Si el usuario no tiene un cliente, crea uno
        cliente_actual = Cliente.objects.create(user=request.user, nombre=request.user.username, correo=request.user.email)

    if request.method == 'POST':
        form = ReservacionForm(request.POST)
        if form.is_valid():
            # Utiliza el cliente actualmente autenticado
            cliente_instance = cliente_actual

            # Verifica si ya existe una reserva para la misma mesa, fecha y hora
            mesa = form.cleaned_data['mesa']
            fecha_reservacion = form.cleaned_data['fecha']
            hora_reservacion = form.cleaned_data['hora']

            existing_reserva = Reserva.objects.filter(
                mesa=mesa,
                fecha=fecha_reservacion,
                hora=hora_reservacion
            ).exclude(cliente=cliente_instance).first()

            if existing_reserva:
                messages.error(request, 'Lo sentimos la mesa ya a sido reservada para esa fecha y hora.')
            else:
                # Crea la reserva y completa la fecha y hora con los valores del formulario
                reserva = form.save(commit=False)
                reserva.cliente = cliente_instance
                reserva.save()

                # Actualizar el formulario para una nueva reserva
                form = ReservacionForm(initial={'cliente': request.user.cliente})

                # Agregar un mensaje de éxito
                messages.success(request, 'Reserva creada exitosamente. ¡Gracias!')

    else:
        # Inicializa el formulario con valores predeterminados y el cliente actual
        form = ReservacionForm(initial={'cliente': cliente_actual})

    return render(request, 'myapp/hacer_reservacion.html', {'form': form, 'cliente_actual': cliente_actual})

def ver_reservas(request):
    reservas = Reserva.objects.all()
    return render(request, 'myapp/ver_reservas.html', {'reservas': reservas})

def cerrar_sesion(request):
    logout(request)
    return redirect('inicio')
