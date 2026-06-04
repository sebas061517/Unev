from django.db import models

class Aula(models.Model):
    TIPO_AULA_CHOICES = [
        ('teoria', 'Teoría'),
        ('practica', 'Práctica'),
        ('laboratorio', 'Laboratorio'),
        ('computacion', 'Computación'),
        ('audiovisual', 'Audiovisual'),
    ]
    
    ESTADO_CHOICES = [
        ('disponible', 'Disponible'),
        ('ocupada', 'Ocupada'),
        ('mantenimiento', 'En Mantenimiento'),
        ('fuera_servicio', 'Fuera de Servicio'),
    ]
    
    codigo = models.CharField(max_length=10, unique=True, verbose_name="Código")
    edificio = models.CharField(max_length=50, verbose_name="Edificio")
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Aula")
    piso = models.IntegerField(verbose_name="Piso")
    capacidad = models.IntegerField(verbose_name="Capacidad")
    tipo_aula = models.CharField(max_length=20, choices=TIPO_AULA_CHOICES, verbose_name="Tipo de Aula")
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='disponible', verbose_name="Estado")
    equipamiento = models.TextField(blank=True, null=True, verbose_name="Equipamiento")
    departamento = models.CharField(max_length=100, verbose_name="Departamento")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    
    class Meta:
        verbose_name = "Aula"
        verbose_name_plural = "Aulas"
        ordering = ['edificio', 'piso', 'nombre']
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({self.edificio})"
    
    @property
    def disponibilidad(self):
        return "Disponible" if self.estado == 'disponible' else "No Disponible"
