from django.db import models
from django.contrib.auth.models import User

class Campus(models.Model):
    nombre = models.CharField(max_length = 100, unique = True)

    def __str__(self):
        return self.nombre

class Avisos(models.Model):
    TIPO_ARQ = 'ARQ'
    TIPO_COM = 'COM'
    TIPO_ACT = 'ACT'
    TIPO_OTR = 'OTR'
    TIPO_BARRERA_CHOICES = [
        (TIPO_ARQ, 'Arquitectónica (Rampas, puertas, baños, etc.)'),
        (TIPO_COM, 'Comunicacional (Señalética, web, avisos)'),
        (TIPO_ACT, 'Actitudinal (Discriminación, falta de apoyo)'),
        (TIPO_OTR, 'Otro (Especificar en la descripción)'),
    ]

    ESTADO_NUEVO = 'NUE'
    ESTADO_REVISION = 'REV'
    ESTADO_RESUELTO = 'RES'
    ESTADO_CHOICES = [
        (ESTADO_NUEVO, 'Nuevo'),
        (ESTADO_REVISION, 'En Revisión'),
        (ESTADO_RESUELTO, 'Resuelto'),
    ]

    titulo = models.CharField(max_length = 200)
    contenido = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add =True)

    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    campus = models.ForeignKey(Campus, on_delete=models.CASCADE)
    ubicacion = models.CharField(max_length=255, blank=True)

    estado = models.CharField(
        max_length=3,
        choices=ESTADO_CHOICES,
        default=ESTADO_NUEVO
    )

    tipo_barrera = models.CharField(
        max_length=3,
        choices=TIPO_BARRERA_CHOICES,
        default=TIPO_ARQ
    )

    imagen = models.ImageField(
        upload_to='avisos_imagenes/',
        null=True,
        blank=True
    )

    def __str__(self):
        return f'"{self.titulo}" por {self.autor.username}'