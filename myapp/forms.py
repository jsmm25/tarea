# myapp/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Reserva, Cliente

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['cliente', 'fecha', 'hora', 'comentarios']

class RegistroForm(UserCreationForm):
    email = forms.EmailField(max_length=200, help_text='Required')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class ReservacionForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['cliente', 'fecha', 'hora', 'comentarios', 'piso', 'mesa']

    fecha = forms.DateField(
        label='Fecha de Reservación',
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=True
    )
    hora = forms.TimeField(
        label='Hora de Reservación',
        widget=forms.TimeInput(attrs={'type': 'time'}),
        required=True
    )

    # Define las opciones para los campos piso y mesa
    PISO_CHOICES = [(1, 'Piso 1'), (2, 'Piso 2')]
    MESA_CHOICES = [(i, f'Mesa {i}') for i in range(1, 51)]

    # Agrega los campos piso y mesa al formulario
    piso = forms.ChoiceField(
        label='Piso',
        choices=PISO_CHOICES,
        required=True,
    )
    
    mesa = forms.ChoiceField(
        label='Mesa',
        choices=MESA_CHOICES,
        required=True,
    )

    comentarios = forms.CharField(
        label='Comentarios',
        widget=forms.Textarea(attrs={'rows': 2, 'cols': 30}),  # Ajusta el tamaño aquí
        required=False,
    )

    def clean(self):
        cleaned_data = super().clean()
        fecha_reservacion = cleaned_data.get('fecha')
        hora_reservacion = cleaned_data.get('hora')
        mesa = cleaned_data.get('mesa')

        # Verificar si ya existe una reserva para la misma mesa, fecha y hora
        existing_reserva = Reserva.objects.filter(
            fecha=fecha_reservacion,
            hora=hora_reservacion,
            mesa=mesa
        ).exclude(id=self.instance.id if self.instance else None).first()

        if existing_reserva:
            raise forms.ValidationError(
                'Lo sentimos la mesa ya a sido reservada para esa fecha y hora.',
                code='existing_reserva',
            )

        return cleaned_data
