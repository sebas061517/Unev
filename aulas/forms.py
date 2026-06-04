from django import forms
from django.core.exceptions import ValidationError
from .models import Aula

class AulaForm(forms.ModelForm):
    class Meta:
        model = Aula
        fields = ['codigo', 'edificio', 'nombre', 'piso', 'capacidad', 'tipo_aula', 'estado', 'equipamiento', 'departamento']
        widgets = {
            'codigo': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'placeholder': 'Ej: AUL001',
                'maxlength': '10'
            }),
            'edificio': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'placeholder': 'Nombre del edificio',
                'maxlength': '50'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'placeholder': 'Nombre del aula',
                'maxlength': '100'
            }),
            'piso': forms.NumberInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'min': 0, 
                'max': 10
            }),
            'capacidad': forms.NumberInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'min': 1, 
                'max': 200
            }),
            'tipo_aula': forms.Select(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500'
            }),
            'estado': forms.Select(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500'
            }),
            'equipamiento': forms.Textarea(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'rows': 3, 
                'placeholder': 'Descripción del equipamiento disponible'
            }),
            'departamento': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500', 
                'placeholder': 'Nombre del departamento',
                'maxlength': '100'
            }),
        }
        labels = {
            'codigo': 'Código del Aula',
            'edificio': 'Edificio',
            'nombre': 'Nombre del Aula',
            'piso': 'Piso',
            'capacidad': 'Capacidad',
            'tipo_aula': 'Tipo de Aula',
            'estado': 'Estado',
            'equipamiento': 'Equipamiento',
            'departamento': 'Departamento',
        }
    
    def clean_codigo(self):
        codigo = self.cleaned_data.get('codigo')
        if codigo:
            codigo = codigo.upper().strip()
            # Verificar si el código ya existe (excluyendo la instancia actual si se está editando)
            query = Aula.objects.filter(codigo=codigo)
            if self.instance.pk:
                query = query.exclude(pk=self.instance.pk)
            if query.exists():
                raise ValidationError('Este código de aula ya existe. Por favor, elige otro código.')
        return codigo
    
    def clean_piso(self):
        piso = self.cleaned_data.get('piso')
        if piso is not None:
            if piso < 0:
                raise ValidationError('El piso no puede ser negativo.')
            if piso > 10:
                raise ValidationError('El piso no puede ser mayor a 10.')
        return piso
    
    def clean_capacidad(self):
        capacidad = self.cleaned_data.get('capacidad')
        if capacidad is not None:
            if capacidad < 1:
                raise ValidationError('La capacidad debe ser al menos 1.')
            if capacidad > 200:
                raise ValidationError('La capacidad no puede ser mayor a 200.')
        return capacidad

class BuscarAulaForm(forms.Form):
    busqueda = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500',
            'placeholder': 'Buscar por código, nombre o edificio...'
        })
    )
    departamento = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500',
            'placeholder': 'Filtrar por departamento...'
        })
    )
    tipo_aula = forms.ChoiceField(
        choices=[('', 'Todos los tipos')] + Aula.TIPO_AULA_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500'
        })
    )
    estado = forms.ChoiceField(
        choices=[('', 'Todos los estados')] + Aula.ESTADO_CHOICES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-emerald-500'
        })
    )
