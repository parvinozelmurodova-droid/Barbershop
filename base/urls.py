from django.urls import path
from .views import barbershop



urlpatterns = [
    path('', barbershop)
]
