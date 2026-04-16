from django.urls import path
from . import views #importo las vistas asi llamadads en py (son controllers en express)

# Rutas de la app 'game' — se montan bajo el prefijo /api/ (definido en urls.py principal)

urlpatterns = [
    #usuarios
    path('usuario/crear/', views.CrearUsuario.as_view()),
    path('usuario/<str:username>/', views.EstadoUsuario.as_view()),
    #str es un param dinamico, osea que puede cambiar

    #juego
    path('juego/accion/', views.EjecutarAccion.as_view()),

    #Ranking
    path('ranking/', views.Ranking.as_view()),
]