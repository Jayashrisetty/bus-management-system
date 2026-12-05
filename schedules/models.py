from django.db import models
from django.core.validators import MinValueValidator
from routes.models import BusRoute

class Schedule(models.Model):
    route = models.ForeignKey(BusRoute, on_delete=models.CASCADE)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.FloatField()
    seat_capacity = models.PositiveIntegerField(
        default=40,
        validators=[MinValueValidator(1)],
    )

    def __str__(self):
        return f"{self.route} | {self.departure_time} - {self.arrival_time}"
