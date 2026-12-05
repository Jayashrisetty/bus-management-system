from django.shortcuts import render

from bookings.models import Booking
from payments.models import Payment
from routes.models import BusRoute
from schedules.models import Schedule


def home(request):
    context = {
        "route_count": BusRoute.objects.count(),
        "schedule_count": Schedule.objects.count(),
        "booking_count": Booking.objects.count(),
        "payment_count": Payment.objects.count(),
    }
    return render(request, "core/home.html", context)
