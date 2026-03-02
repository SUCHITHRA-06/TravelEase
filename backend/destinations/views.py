from django.shortcuts import render
from django.db.models import Q
from .models import Destination

def destination_list(request):
    queryset = Destination.objects.all()
    q = request.GET.get('q', '').strip()
    if q:
        queryset = queryset.filter(
            Q(name__icontains=q) | Q(category__icontains=q) | Q(description__icontains=q)
        )
    return render(request, 'destinations.html', {'destinations': queryset})
