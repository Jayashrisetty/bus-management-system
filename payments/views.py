from django.shortcuts import render
from .models import Payment

def payments_list(request):
    payments = Payment.objects.select_related(
        "booking__schedule__route"
    ).order_by("-payment_date")
    return render(request, "payments/payments_list.html", {"payments": payments})
