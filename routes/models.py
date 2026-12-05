from django.db import models

class BusRoute(models.Model):
    route_name = models.CharField(max_length=100)
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)
    distance_km = models.FloatField()

    def __str__(self):
        return f"{self.start_point} → {self.end_point} ({self.route_name})"
