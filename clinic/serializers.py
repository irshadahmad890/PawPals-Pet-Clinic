from rest_framework import serializers
from .models import Owner, Pet, Appointment

class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = "__all__"
        read_only_fields = ["id", "email", "created_at", "updated_at"]

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at"]

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at"]
