from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("owners", views.OwnerViewSet, basename="owner")
router.register("pets", views.PetViewSet, basename="pet")
router.register("appointments", views.AppointmentViewSet, basename="appointment")

urlpatterns = [
    path("login/", obtain_auth_token, name="api-login"),
    path("profile/", views.ProfileView.as_view(), name="api-profile"),
    path("", include(router.urls)),
]