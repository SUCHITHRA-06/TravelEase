from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from destinations.models import Destination

from datetime import date as py_date

@login_required
def my_trips(request):
    user_bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'trips.html', {'bookings': user_bookings})

@login_required
def book_destination(request):
    if request.method == 'POST':
        dest_id = request.POST.get('dest_id')
        transport_type = request.POST.get('transport_type')
        stay_type = request.POST.get('stay_type')
        date = request.POST.get('date')
        
        if date and str(date) < str(py_date.today()):
            messages.error(request, "Booking date cannot be in the past.")
            return redirect('home')
            
        destination = get_object_or_404(Destination, id=dest_id)
        passengers_raw = request.POST.get('passengers', 1)
        try:
            passengers = int(passengers_raw)
        except ValueError:
            passengers = 1

        # 1. Inventory Validation
        from transport.models import Transport
        from stay.models import Stay
        
        transport = Transport.objects.filter(type=transport_type).first()
        stay = Stay.objects.filter(type=stay_type).first()
        
        if transport and transport.available_seats < passengers:
            messages.error(request, f"Sorry, only {transport.available_seats} seats available for {transport_type}.")
            return redirect('home')
        
        if stay and stay.available_rooms < 1:
            messages.error(request, f"Sorry, no {stay_type} rooms available.")
            return redirect('home')

        # 2. Process Booking
        total_price = destination.price * passengers
        
        Booking.objects.create(
            user=request.user,
            destination=destination,
            transport_type=transport_type,
            stay_type=stay_type,
            date=date,
            passengers=passengers,
            total_price=total_price,
            status='Booked'
        )
        
        # 3. Decrement Inventory
        if transport:
            transport.available_seats -= passengers
            transport.save()
        if stay:
            stay.available_rooms -= 1
            stay.save()

        messages.success(request, f"Trip to {destination.name} booked successfully!")
        return redirect('trips')
    return redirect('home')

@login_required
def edit_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if request.method == 'POST':
        new_transport_type = request.POST.get('transport_type')
        new_stay_type = request.POST.get('stay_type')
        new_date = request.POST.get('date')
        try:
            new_passengers = int(request.POST.get('passengers', 1))
        except ValueError:
            new_passengers = booking.passengers

        from transport.models import Transport
        from stay.models import Stay

        # Inventory Adjustment Logic
        # 1. Transport
        old_transport = Transport.objects.filter(type=booking.transport_type).first()
        new_transport = Transport.objects.filter(type=new_transport_type).first()

        if booking.transport_type == new_transport_type:
            # Same transport, check seat delta
            delta = new_passengers - booking.passengers
            if new_transport and new_transport.available_seats < delta:
                messages.error(request, f"Not enough seats available on {new_transport_type}.")
                return redirect('trips')
            if new_transport:
                new_transport.available_seats -= delta
                new_transport.save()
        else:
            # Different transport
            if new_transport and new_transport.available_seats < new_passengers:
                messages.error(request, f"Not enough seats available on {new_transport_type}.")
                return redirect('trips')
            # Return old seats
            if old_transport:
                old_transport.available_seats += booking.passengers
                old_transport.save()
            # Take new seats
            if new_transport:
                new_transport.available_seats -= new_passengers
                new_transport.save()

        # 2. Stay
        old_stay = Stay.objects.filter(type=booking.stay_type).first()
        new_stay = Stay.objects.filter(type=new_stay_type).first()

        if booking.stay_type != new_stay_type:
            if new_stay and new_stay.available_rooms < 1:
                messages.error(request, f"No rooms available for {new_stay_type}.")
                # Rollback transport if possible? (Simpler to just error out for now)
                return redirect('trips')
            if old_stay:
                old_stay.available_rooms += 1
                old_stay.save()
            if new_stay:
                new_stay.available_rooms -= 1
                new_stay.save()

        # Update Booking
        booking.transport_type = new_transport_type
        booking.stay_type = new_stay_type
        booking.date = new_date
        booking.passengers = new_passengers
        booking.total_price = booking.destination.price * new_passengers
        booking.save()

        messages.success(request, "Trip details updated successfully!")
        return redirect('trips')

    return redirect('trips')

@login_required
def cancel_booking(request, booking_id):
    if request.method != 'POST':
        messages.error(request, "Invalid request method.")
        return redirect('trips')
        
    if request.user.is_staff:
        booking = get_object_or_404(Booking, id=booking_id)
    else:
        booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status == 'Cancelled':
        messages.warning(request, "This booking is already cancelled.")
    else:
        booking.status = 'Cancelled'
        booking.save()
        
        # Increment Inventory back
        from transport.models import Transport
        from stay.models import Stay
        
        transport = Transport.objects.filter(type=booking.transport_type).first()
        stay = Stay.objects.filter(type=booking.stay_type).first()
        
        if transport:
            transport.available_seats += booking.passengers
            transport.save()
        if stay:
            stay.available_rooms += 1
            stay.save()
            
        messages.success(request, "Booking cancelled successfully.")
    
    # Redirect back to where the user came from (Referer) or fallback to trips
    referer = request.META.get('HTTP_REFERER')
    if referer:
        return redirect(referer)
    return redirect('trips')
