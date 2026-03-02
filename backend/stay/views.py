from django.shortcuts import render
from .models import Stay

def stay_view(request):
    stays = Stay.objects.all()
    return render(request, 'stay.html', {'stays': stays})
