from django.shortcuts import render
from django.db.models import F, IntegerField, Sum, Value
from django.db.models.functions import Coalesce

from .models import Schedule

def schedules_list(request):
    schedules = (
        Schedule.objects.select_related("route")
        .annotate(
            seats_reserved=Coalesce(
                Sum("booking__seats_booked"),
                Value(0),
                output_field=IntegerField(),
            )
        )
        .annotate(available_seats=F("seat_capacity") - F("seats_reserved"))
        .order_by("departure_time")
    )
    return render(request, "schedules/schedules_list.html", {"schedules": schedules})
