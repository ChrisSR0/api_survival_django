from django.db import models
from django.contrib.auth.models import User  # Reutilizamos el User de Django


class Accion(models.Model):
    """Representa una acción disponible en el juego (buscar comida, descansar, explorar)."""
    nombre = models.CharField(max_length=100)  # Nombre único, ejmpplo: "buscar_comida"
    impacto_base = models.IntegerField()       # Positivo (+vida) o negativo (-vida)

    def __str__(self):
        return self.nombre


class EstadoJugador(models.Model):
    """Estado actual de un jugador durante la partida."""
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    # OneToOneField = cada jugador tiene UN solo estado (como una cedula)
    # CASCADE = si el usuario se borra, su estado también se borra
    vida = models.IntegerField(default=100)
    energia = models.IntegerField(default=100)
    recursos = models.IntegerField(default=50)
    dias_sobrevividos = models.IntegerField(default=0)

    def __str__(self):
        return f"Estado de {self.usuario.username}"
