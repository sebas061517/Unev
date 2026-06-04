from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Aula
from .forms import AulaForm, BuscarAulaForm


def _build_preserved_query(params):
    querydict = params.copy()
    if 'page' in querydict:
        del querydict['page']
    query_string = querydict.urlencode()
    return f"&{query_string}" if query_string else ''

def lista_aulas(request):
    aulas = Aula.objects.all().order_by('edificio', 'piso', 'nombre')
    form_busqueda = BuscarAulaForm()
    
    # Aplicar filtros si se proporcionan
    busqueda = request.GET.get('busqueda')
    if busqueda:
        aulas = aulas.filter(
            Q(codigo__icontains=busqueda) |
            Q(nombre__icontains=busqueda) |
            Q(edificio__icontains=busqueda)
        )
    
    departamento = request.GET.get('departamento')
    if departamento:
        aulas = aulas.filter(departamento__icontains=departamento)
    
    tipo_aula = request.GET.get('tipo_aula')
    if tipo_aula:
        aulas = aulas.filter(tipo_aula=tipo_aula)
    
    estado = request.GET.get('estado')
    if estado:
        aulas = aulas.filter(estado=estado)
    
    # Paginación
    paginator = Paginator(aulas, 10)  # 10 aulas por página
    page = request.GET.get('page')
    
    try:
        aulas_paginadas = paginator.page(page)
    except PageNotAnInteger:
        aulas_paginadas = paginator.page(1)
    except EmptyPage:
        aulas_paginadas = paginator.page(paginator.num_pages)
    
    context = {
        'aulas': aulas_paginadas,
        'form_busqueda': form_busqueda,
        'preserved_query': _build_preserved_query(request.GET),
    }
    return render(request, 'aulas/lista.html', context)

def detalle_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk)
    return render(request, 'aulas/detalle.html', {'aula': aula})

def crear_aula(request):
    if request.method == 'POST':
        form = AulaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aula creada exitosamente.')
            return redirect('aulas:lista')
    else:
        form = AulaForm()
    return render(request, 'aulas/form.html', {'form': form, 'titulo': 'Crear Aula'})

def editar_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk)
    if request.method == 'POST':
        form = AulaForm(request.POST, instance=aula)
        if form.is_valid():
            form.save()
            messages.success(request, 'Aula actualizada exitosamente.')
            return redirect('aulas:detalle', pk=aula.pk)
    else:
        form = AulaForm(instance=aula)
    return render(request, 'aulas/form.html', {'form': form, 'titulo': 'Editar Aula'})

def eliminar_aula(request, pk):
    aula = get_object_or_404(Aula, pk=pk)
    if request.method == 'POST':
        aula.delete()
        messages.success(request, 'Aula eliminada exitosamente.')
        return redirect('aulas:lista')
    return render(request, 'aulas/confirmar_eliminar.html', {'aula': aula})

def buscar_aulas(request):
    form = BuscarAulaForm(request.GET)
    aulas = Aula.objects.all().order_by('edificio', 'piso', 'nombre')
    
    if form.is_valid():
        if form.cleaned_data['busqueda']:
            busqueda = form.cleaned_data['busqueda']
            aulas = aulas.filter(
                Q(codigo__icontains=busqueda) |
                Q(nombre__icontains=busqueda) |
                Q(edificio__icontains=busqueda)
            )
        
        if form.cleaned_data['departamento']:
            aulas = aulas.filter(departamento__icontains=form.cleaned_data['departamento'])
        
        if form.cleaned_data['tipo_aula']:
            aulas = aulas.filter(tipo_aula=form.cleaned_data['tipo_aula'])
        
        if form.cleaned_data['estado']:
            aulas = aulas.filter(estado=form.cleaned_data['estado'])
    
    # Paginación para búsqueda
    paginator = Paginator(aulas, 10)
    page = request.GET.get('page')
    
    try:
        aulas_paginadas = paginator.page(page)
    except PageNotAnInteger:
        aulas_paginadas = paginator.page(1)
    except EmptyPage:
        aulas_paginadas = paginator.page(paginator.num_pages)
    
    context = {
        'form': form,
        'aulas': aulas_paginadas,
        'preserved_query': _build_preserved_query(request.GET),
    }
    return render(request, 'aulas/buscar.html', context)
