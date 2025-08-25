from django.db import models
from libro.models import Libro

# Create your models here.
class Prestamo(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)
    fecha_prestamo = models.DateField()
    fecha_devolucion = models.DateField()
    usuario = models.CharField(max_length=100)
   


    def __str__(self):
        return f"Prestamo de {self.libro} a {self.usuario}"
