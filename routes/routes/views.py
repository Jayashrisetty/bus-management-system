from django.http import HttpResponse
from .models import BusRoute

def index(request):
    routes = BusRoute.objects.all()
    routes_list = ", ".join([str(route) for route in routes])
    return HttpResponse(f"🚍 Routes: {routes_list}")
