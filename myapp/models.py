# myapp/models.py

from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=255)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre

class Reserva(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField()
    comentarios = models.TextField(default='ValorPredeterminado')
    piso = models.IntegerField()
    mesa = models.IntegerField()

    def __str__(self):
        return f"{self.cliente} - {self.fecha} - {self.hora}"
