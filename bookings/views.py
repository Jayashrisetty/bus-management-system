from decimal import Decimal

from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render

from payments.models import Payment
from schedules.models import Schedule
from .forms import BookingForm
from .models import Booking


def bookings_list(request):
    bookings = Booking.objects.select_related("schedule__route").order_by("-pk")
    return render(request, "bookings/bookings_list.html", {"bookings": bookings})


def booking_create(request):
    form = BookingForm(
        request.POST or None,
        initial={"schedule": request.GET.get("schedule")},
    )
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            schedule = get_object_or_404(
                Schedule.objects.select_for_update().select_related("route"),
                pk=form.cleaned_data["schedule"].pk,
            )
            seats_reserved = (
                Booking.objects.filter(schedule=schedule).aggregate(
                    total=Sum("seats_booked")
                )["total"]
                or 0
            )
            seats_requested = form.cleaned_data["seats_booked"]
            available_seats = schedule.seat_capacity - seats_reserved

            if seats_requested > available_seats:
                form.add_error(
                    "seats_booked",
                    f"Only {available_seats} seat(s) remain for this trip.",
                )
            else:
                booking = form.save(commit=False)
                booking.schedule = schedule
                booking.save()
                Payment.objects.create(
                    booking=booking,
                    passenger_name=booking.passenger_name,
                    amount=Decimal(str(schedule.fare)) * seats_requested,
                    status=Payment.Status.DEMO,
                )
                return redirect("booking_success", booking_id=booking.pk)

    return render(request, "bookings/booking_form.html", {"form": form})


def booking_success(request, booking_id):
    booking = get_object_or_404(
        Booking.objects.select_related("schedule__route", "payment"),
        pk=booking_id,
    )
    return render(request, "bookings/booking_success.html", {"booking": booking})
