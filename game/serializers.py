from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Accion, EstadoJugador


class UserSerializer(serializers.ModelSerializer):
    """Serializer para crear usuarios nuevos."""

    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {
            'password': {'write_only': True}  # La contraseña nunca se devuelve
        }

    def create(self, validated_data):
        # create_user encripta la contraseña automáticamente
        user = User.objects.create_user(**validated_data)
        # Al crear el usuario, se crea su estado vinculado automáticamente
        EstadoJugador.objects.create(usuario=user)
        return user


class AccionSerializer(serializers.ModelSerializer):
    """Serializer para listar y crear acciones del juego."""

    class Meta:
        model = Accion
        fields = '__all__'  # Expone todos los campos del modelo


class EstadoJugadorSerializer(serializers.ModelSerializer):
    """Serializer para mostrar el estado actual de un jugador."""

    username = serializers.CharField(source='usuario.username', read_only=True)

    class Meta:
        model = EstadoJugador
        fields = ['username', 'vida', 'energia', 'recursos', 'dias_sobrevividos']
