from django.urls import path
from . import views

urlpatterns = [
    path('', views.schedules_list, name='schedules_list'),
]
