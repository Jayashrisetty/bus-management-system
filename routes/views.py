from django.shortcuts import render
from .models import BusRoute

def routes_list(request):
    routes = BusRoute.objects.all()
    return render(request, 'routes/routes_list.html', {'routes': routes})
