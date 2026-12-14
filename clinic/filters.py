import django_filters
from .models import Appointment

class AppointmentFilter(django_filters.FilterSet):
    date = django_filters.DateFilter(field_name="date")
    date_after = django_filters.DateFilter(field_name="date", lookup_expr="gte")
    date_before = django_filters.DateFilter(field_name="date", lookup_expr="lte")

    class Meta:
        model = Appointment
        fields = ["date", "date_after", "date_before"]