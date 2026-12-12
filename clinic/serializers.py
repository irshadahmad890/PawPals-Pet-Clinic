from rest_framework import serializers
from .models import Owner, Pet, Appointment

class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = ["id", "name", "phone", "email", "created_at", "updated_at"]
        read_only_fields = ["id", "email", "created_at", "updated_at"]

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = ["id", "name", "species", "owner", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ["id", "date", "time", "pet", "reason", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]
