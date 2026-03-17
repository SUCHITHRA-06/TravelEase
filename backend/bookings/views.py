from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from destinations.models import Destination
from transport.models import Transport
from stay.models import Stay

from datetime import datetime, date as py_date
from decimal import Decimal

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
        date_str = request.POST.get('date')
        if not date_str:
            messages.error(request, "Please select a date.")
            return redirect('home')
            
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            messages.error(request, "Invalid date format.")
            return redirect('home')
        
        if date < py_date.today():
            messages.error(request, "Booking date cannot be in the past.")
            return redirect('home')
            
        destination = get_object_or_404(Destination, id=dest_id)
        passengers_raw = request.POST.get('passengers', 1)
        try:
            passengers = int(passengers_raw)
        except ValueError:
            passengers = 1

        # 1. Inventory Validation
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
        paid_amount = total_price * Decimal('0.1') # 10% payment
        
        Booking.objects.create(
            user=request.user,
            destination=destination,
            transport_type=transport_type,
            stay_type=stay_type,
            date=date,
            passengers=passengers,
            total_price=total_price,
            paid_amount=paid_amount,
            is_fully_paid=False,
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
    
    # Check if this is an AJAX/JSON request
    is_json = request.content_type and 'application/json' in request.content_type
    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest' or is_json

    if request.method == 'POST':
        try:
            # Handle both JSON and Form data
            if is_json:
                import json
                try:
                    data = json.loads(request.body)
                except json.JSONDecodeError:
                    return JsonResponse({'status': 'error', 'error': 'Invalid JSON data.'}, status=400)
                
                new_transport_type = data.get('transport_type')
                new_stay_type = data.get('stay_type')
                new_date_str = data.get('date')
                try:
                    new_passengers = int(data.get('passengers', 1))
                except (ValueError, TypeError):
                    new_passengers = booking.passengers
            else:
                new_transport_type = request.POST.get('transport_type')
                new_stay_type = request.POST.get('stay_type')
                new_date_str = request.POST.get('date')
                try:
                    new_passengers = int(request.POST.get('passengers', 1))
                except (ValueError, TypeError):
                    new_passengers = booking.passengers

            # Parse date
            if new_date_str:
                try:
                    new_date = datetime.strptime(new_date_str, '%Y-%m-%d').date()
                except ValueError:
                    new_date = booking.date
            else:
                new_date = booking.date

            # Inventory Adjustment
            # 1. Transport Adjustment
            if booking.transport_type != new_transport_type or booking.passengers != new_passengers:
                old_t = Transport.objects.filter(type=booking.transport_type).first()
                new_t = Transport.objects.filter(type=new_transport_type).first()
                
                if new_t:
                    # Check availability: (seats in new_t) + (seats we might release if same type)
                    current_available = new_t.available_seats
                    if booking.transport_type == new_transport_type:
                        current_available += booking.passengers
                    
                    if current_available < new_passengers:
                        if is_ajax:
                            return JsonResponse({'status': 'error', 'error': f'Not enough seats available for {new_transport_type}.'}, status=400)
                        messages.error(request, "Not enough seats.")
                        return redirect('trips')
                
                # Apply changes
                if old_t:
                    old_t.available_seats += booking.passengers
                    old_t.save()
                
                # Re-fetch new_t in case it was the same as old_t
                if booking.transport_type == new_transport_type:
                    new_t = old_t
                else:
                    new_t = Transport.objects.filter(type=new_transport_type).first()
                
                if new_t:
                    new_t.available_seats -= new_passengers
                    new_t.save()

            # 2. Stay Adjustment
            if booking.stay_type != new_stay_type:
                old_s = Stay.objects.filter(type=booking.stay_type).first()
                new_s = Stay.objects.filter(type=new_stay_type).first()
                
                if new_s and new_s.available_rooms < 1:
                    if is_ajax:
                        return JsonResponse({'status': 'error', 'error': f'No rooms available for {new_stay_type}.'}, status=400)
                    messages.error(request, "No rooms available.")
                    return redirect('trips')
                
                if old_s:
                    old_s.available_rooms += 1
                    old_s.save()
                
                if new_s:
                    new_s.available_rooms -= 1
                    new_s.save()

            # Update Booking fields
            booking.transport_type = new_transport_type
            booking.stay_type = new_stay_type
            booking.date = new_date
            booking.passengers = new_passengers
            
            # Recalculate price
            old_total = booking.total_price
            if booking.destination:
                new_total = booking.destination.price * new_passengers
            elif booking.transport:
                new_total = booking.transport.price * new_passengers
            elif booking.stay:
                new_total = booking.stay.price_per_night * new_passengers
            else:
                new_total = booking.total_price
                
            booking.total_price = new_total
            
            if not booking.is_fully_paid:
                booking.paid_amount = new_total * Decimal('0.1')
            else:
                if new_total > old_total:
                    booking.is_fully_paid = False
                elif new_total < old_total:
                    booking.paid_amount = new_total
                
            booking.save()

            if is_ajax:
                return JsonResponse({
                    'status': 'success', 
                    'date_formatted': booking.date.strftime('%B %d, %Y') if booking.date else '', 
                    'passengers': booking.passengers, 
                    'transport_type': booking.transport_type, 
                    'stay_type': booking.stay_type,
                    'total_price': float(booking.total_price),
                    'paid_amount': float(booking.paid_amount),
                    'pending_amount': float(booking.pending_amount),
                    'is_fully_paid': booking.is_fully_paid
                })

            messages.success(request, "Trip updated successfully!")
            return redirect('trips')

        except Exception as e:
            if is_ajax:
                return JsonResponse({'status': 'error', 'error': str(e)}, status=500)
            messages.error(request, f"Error updating trip: {str(e)}")
            return redirect('trips')

    return redirect('trips')

    return redirect('trips')

@login_required
def cancel_booking(request, booking_id):
    if request.method != 'POST':
        messages.error(request, "Invalid request method.")
        referer = request.META.get('HTTP_REFERER')
        if referer: return redirect(referer)
        return redirect('admin_dashboard' if request.user.is_staff else 'trips')
        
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
        if booking.transport:
            booking.transport.available_seats += booking.passengers
            booking.transport.save()
        elif booking.transport_type:
            t = Transport.objects.filter(type=booking.transport_type).first()
            if t:
                t.available_seats += booking.passengers
                t.save()

        if booking.stay:
            booking.stay.available_rooms += 1
            booking.stay.save()
        elif booking.stay_type:
            s = Stay.objects.filter(type=booking.stay_type).first()
            if s:
                s.available_rooms += 1
                s.save()
            
        messages.success(request, "Booking cancelled successfully.")
    
    referer = request.META.get('HTTP_REFERER')
    if referer:
        return redirect(referer)
    return redirect('trips')

@login_required
def book_transport(request):
    if request.method == 'POST':
        transport_id = request.POST.get('transport_id')
        date_str = request.POST.get('date')
        
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else py_date.today()
        except ValueError:
            date = py_date.today()
            
        passengers = int(request.POST.get('passengers', 1))
        
        transport = get_object_or_404(Transport, id=transport_id)
        
        if transport.available_seats < passengers:
            messages.error(request, f"Not enough seats available.")
            return redirect('transport')
            
        total_price = transport.price * passengers
        paid_amount = total_price * Decimal('0.1')
        
        Booking.objects.create(
            user=request.user,
            transport=transport,
            transport_type=transport.type,
            date=date,
            passengers=passengers,
            total_price=total_price,
            paid_amount=paid_amount,
            is_fully_paid=False,
            status='Booked'
        )
        
        transport.available_seats -= passengers
        transport.save()
        
        messages.success(request, f"Transport {transport.name} booked!")
        return redirect('trips')
    return redirect('transport')

@login_required
def book_stay(request):
    if request.method == 'POST':
        stay_id = request.POST.get('stay_id')
        date_str = request.POST.get('date')
        
        try:
            date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else py_date.today()
        except ValueError:
            date = py_date.today()
            
        rooms = int(request.POST.get('rooms', 1))
        
        stay = get_object_or_404(Stay, id=stay_id)
        
        if stay.available_rooms < rooms:
            messages.error(request, f"Not enough rooms available.")
            return redirect('stay')
            
        total_price = stay.price_per_night * rooms
        paid_amount = total_price * Decimal('0.1')
        
        Booking.objects.create(
            user=request.user,
            stay=stay,
            stay_type=stay.type,
            date=date,
            passengers=rooms,
            total_price=total_price,
            paid_amount=paid_amount,
            is_fully_paid=False,
            status='Booked'
        )
        
        stay.available_rooms -= rooms
        stay.save()
        
        messages.success(request, f"Stay at {stay.name} booked!")
        return redirect('trips')
    return redirect('stay')
@login_required
def pay_remaining(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.is_fully_paid:
        messages.info(request, "This booking is already fully paid.")
    else:
        booking.paid_amount = booking.total_price
        booking.is_fully_paid = True
        booking.save()
        messages.success(request, "Remaining amount paid successfully!")
    return redirect('trips')

@login_required
def collect_cash(request, booking_id):
    if not request.user.is_staff:
        messages.error(request, "Unauthorized access.")
        return redirect('home')
    
    booking = get_object_or_404(Booking, id=booking_id)
    booking.paid_amount = booking.total_price
    booking.is_fully_paid = True
    booking.save()
    messages.success(request, f"Cash collected for booking #{booking.id}. Payment complete.")
    return redirect('admin_dashboard')
