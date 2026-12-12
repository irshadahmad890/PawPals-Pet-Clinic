from django.urls import path
from .views import (
    OwnerListCreateView, OwnerDetailView,
    PetListCreateView, PetDetailView,
    AppointmentListCreateView, AppointmentDetailView
)

urlpatterns = [
    path("owners/", OwnerListCreateView.as_view(), name="owner-list"),
    path("owners/<int:pk>/", OwnerDetailView.as_view(), name="owner-detail"),
    path("pets/", PetListCreateView.as_view(), name="pet-list"),
    path("pets/<int:pk>/", PetDetailView.as_view(), name="pet-detail"),
    path("appointments/", AppointmentListCreateView.as_view(), name="appointment-list"),
    path("appointments/<int:pk>/", AppointmentDetailView.as_view(), name="appointment-detail"),
]