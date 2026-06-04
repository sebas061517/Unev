from django.urls import path
from . import views

app_name = 'aulas'

urlpatterns = [
    path('', views.lista_aulas, name='lista'),
    path('crear/', views.crear_aula, name='crear'),
    path('<int:pk>/', views.detalle_aula, name='detalle'),
    path('<int:pk>/editar/', views.editar_aula, name='editar'),
    path('<int:pk>/eliminar/', views.eliminar_aula, name='eliminar'),
    path('buscar/', views.buscar_aulas, name='buscar'),
]

