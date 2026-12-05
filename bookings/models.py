from django.db import models
from django.core.validators import MinValueValidator
from schedules.models import Schedule

class Booking(models.Model):
    passenger_name = models.CharField(max_length=100)
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE)
    seats_booked = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    def __str__(self):
        return f"{self.passenger_name} | {self.schedule}"
