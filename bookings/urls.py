from django.urls import path
from . import views

urlpatterns = [
    path('', views.bookings_list, name='bookings_list'),
    path('new/', views.booking_create, name='booking_create'),
    path('<int:booking_id>/confirmation/', views.booking_success, name='booking_success'),
]
