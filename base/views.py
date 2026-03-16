from django.shortcuts import render
from .models import Barbershop



def barbershop(request):
    services=Barbershop.objects.all ()
    return render(request,'base.html',{'services':services})
