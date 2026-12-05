from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('routes/', include('routes.urls')),
    path('schedules/', include('schedules.urls')),
    path('bookings/', include('bookings.urls')),
    path('payments/', include('payments.urls')),
]
