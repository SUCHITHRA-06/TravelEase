from django.shortcuts import render
from .models import Transport

def transport_view(request):
    transports = Transport.objects.all()
    return render(request, 'transport.html', {'transports': transports})
