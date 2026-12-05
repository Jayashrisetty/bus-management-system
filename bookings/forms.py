from django import forms
from django.db.models import F, Sum, Value
from django.db.models.functions import Coalesce

from schedules.models import Schedule
from .models import Booking


class AvailableScheduleField(forms.ModelChoiceField):
    def label_from_instance(self, schedule):
        available_seats = schedule.seat_capacity - schedule.seats_reserved
        route = f"{schedule.route.start_point} → {schedule.route.end_point}"
        departure = schedule.departure_time.strftime("%H:%M")
        return (
            f"{route} | {departure} | ₹{schedule.fare:.2f} per seat "
            f"| {available_seats} seats left"
        )


class BookingForm(forms.ModelForm):
    schedule = AvailableScheduleField(
        queryset=Schedule.objects.none(),
        empty_label="Select an available trip",
    )
    seats_booked = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={"min": 1}),
    )

    class Meta:
        model = Booking
        fields = ("passenger_name", "schedule", "seats_booked")
        widgets = {
            "passenger_name": forms.TextInput(attrs={"autocomplete": "name"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["schedule"].queryset = (
            Schedule.objects.select_related("route")
            .annotate(
                seats_reserved=Coalesce(
                    Sum("booking__seats_booked"),
                    Value(0),
                )
            )
            .filter(seat_capacity__gt=F("seats_reserved"))
            .order_by("departure_time")
        )
        self.fields["passenger_name"].label = "Passenger name"
        self.fields["schedule"].label = "Trip"
        self.fields["seats_booked"].label = "Number of seats"

    def clean(self):
        cleaned_data = super().clean()
        schedule = cleaned_data.get("schedule")
        seats_requested = cleaned_data.get("seats_booked")

        if schedule and seats_requested:
            seats_reserved = schedule.seats_reserved
            available_seats = schedule.seat_capacity - seats_reserved
            if seats_requested > available_seats:
                self.add_error(
                    "seats_booked",
                    f"Only {available_seats} seat(s) remain for this trip.",
                )

        return cleaned_data
