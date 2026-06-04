from django.contrib import admin
from .models import Aula

@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'edificio', 'piso', 'capacidad', 'tipo_aula', 'estado', 'departamento')
    list_filter = ('estado', 'tipo_aula', 'departamento', 'edificio', 'piso')
    search_fields = ('codigo', 'nombre', 'edificio')
    list_editable = ('estado',)
    ordering = ('edificio', 'piso', 'nombre')
    list_per_page = 20

