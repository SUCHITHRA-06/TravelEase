from django.shortcuts import render
from django.http import JsonResponse
from .models import Transport

def transport_view(request):
    transports = Transport.objects.all()
    # Get unique from/to locations for the search dropdowns
    from_locations = Transport.objects.values_list('from_location', flat=True).distinct().order_by('from_location')
    to_locations = Transport.objects.values_list('to_location', flat=True).distinct().order_by('to_location')
    return render(request, 'transport.html', {
        'transports': transports,
        'from_locations': from_locations,
        'to_locations': to_locations,
    })

def search_transport(request):
    """AJAX endpoint to filter transports by from/to location and type."""
    from_loc = request.GET.get('from', '').strip()
    to_loc = request.GET.get('to', '').strip()
    mode = request.GET.get('mode', '').strip()

    qs = Transport.objects.all()
    if from_loc:
        qs = qs.filter(from_location__icontains=from_loc)
    if to_loc:
        qs = qs.filter(to_location__icontains=to_loc)
    if mode:
        qs = qs.filter(type__iexact=mode)

    results = []
    for t in qs:
        results.append({
            'id': t.id,
            'name': t.name,
            'type': t.type,
            'from_location': t.from_location,
            'to_location': t.to_location,
            'price': float(t.price),
            'available_seats': t.available_seats,
            'route': t.route,
        })
    return JsonResponse({'results': results})
