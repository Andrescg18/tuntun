from django.db import models
from django.contrib.auth.models import User

class Actividad(models.Model):
    Titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    Creado = models.DateTimeField(auto_now_add=True)
    f_completada = models.DateTimeField(null=True, blank=True)
    importante = models.BooleanField(default=False)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.Titulo + ' por ' + self.usuario.username