from rest_framework import serializers
from .models import Especie, PetCare

class especieserializer(serializers.ModelSerializer):
    class Meta:
        model = Especie
        fields = ["id", "nombre"]

class petcareerializer(serializers.ModelSerializer):
    Especie_nombre = serializers.CharField(source="Especie.nombre", read_only=True)

    class Meta:
        model = PetCare
        fields = ["id", "Especie", "Especie_nombre", "modelo", "anio", "placa", "color", "creado_en"]