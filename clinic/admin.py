from django.contrib import admin
from .models import Owner, Pet, Appointment

# Register your models here.
@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "email", "created_at")
    search_fields = ("name", "phone", "email")

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "species", "owner", "created_at")
    search_fields = ("name", "species", "owner__name")
    list_filter = ("species",)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "date", "time", "pet", "reason", "created_at")
    search_fields = ("pet__name", "reason")
    list_filter = ("date",)
    date_hierarchy = "date"
