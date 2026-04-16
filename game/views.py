import random

# Importamos las clases necesarias de Django y DRF
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Accion, EstadoJugador
from .serializers import AccionSerializer, EstadoJugadorSerializer, UserSerializer


# ── USUARIOS ────────────────────────────────────────────────────────────────

class CrearUsuario(APIView):
    """Registra un nuevo usuario y crea su estado inicial de juego."""

    def post(self, request):
        serializer = UserSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"mensaje": "Usuario creado exitosamente"},
                status=status.HTTP_201_CREATED
            )

        # Devolvemos los errores reales para que el cliente sepa qué falló
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EstadoUsuario(APIView):
    """Consulta el estado actual de un jugador. El username viene en la URL."""

    def get(self, request, username):
        try:
            user = User.objects.get(username=username)
            estado = EstadoJugador.objects.get(usuario=user)
            serializer = EstadoJugadorSerializer(estado)
            return Response(serializer.data)
        except User.DoesNotExist:
            return Response(
                {"error": "Usuario no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )


# ── JUEGO ────────────────────────────────────────────────────────────────────

class EjecutarAccion(APIView):
    """Ejecuta una acción del juego y actualiza el estado del jugador."""

    def post(self, request):
        username = request.data.get('username')
        accion_nombre = request.data.get('accion')

        try:
            user = User.objects.get(username=username)
            estado = EstadoJugador.objects.get(usuario=user)
            accion = Accion.objects.get(nombre=accion_nombre)
        except (User.DoesNotExist, EstadoJugador.DoesNotExist, Accion.DoesNotExist) as e:
            return Response({"error": str(e)}, status=status.HTTP_404_NOT_FOUND)

        # Verificar si el jugador ya perdió antes de continuar
        if estado.vida <= 0 or estado.energia <= 0:
            return Response(
                {"mensaje": "El jugador ya no puede realizar acciones"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Componente aleatorio: el resultado nunca es exactamente el mismo
        variacion = random.randint(-10, 10)
        impacto = accion.impacto_base + variacion

        # max/min evita que los valores salgan del rango 0-100
        estado.vida = max(0, min(100, estado.vida + impacto))
        estado.energia = max(0, min(100, estado.energia - 10))  # cada acción cuesta 10 de energía
        estado.recursos += random.randint(0, 5)                 # cada acción da entre 0 y 5 recursos
        estado.dias_sobrevividos += 1
        estado.save()

        resultado = "vivo" if estado.vida > 0 and estado.energia > 0 else "muerto"

        return Response({
            "accion": accion_nombre,
            "impacto": impacto,
            "estado_actual": EstadoJugadorSerializer(estado).data,
            "resultado": resultado
        })


# ── RANKING ──────────────────────────────────────────────────────────────────

class Ranking(APIView):
    """Lista todos los jugadores ordenados por días sobrevividos (de mayor a menor)."""

    def get(self, request):
        estados = EstadoJugador.objects.all().order_by('-dias_sobrevividos')
        serializer = EstadoJugadorSerializer(estados, many=True)
        return Response(serializer.data)