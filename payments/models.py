from django.db import models


class Payment(models.Model):
    class Status(models.TextChoices):
        DEMO = "demo", "Demo payment (not charged)"
        RECORDED = "recorded", "Existing record (status not tracked)"

    passenger_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    booking = models.OneToOneField(
        "bookings.Booking",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="payment",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.RECORDED,
    )
