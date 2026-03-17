from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Sum
from datetime import datetime, timedelta
from destinations.models import Destination
from bookings.models import Booking
from transport.models import Transport
from stay.models import Stay
from .models import Feedback, User, Header
from .forms import LoginForm, RegisterForm

def home(request):
    featured_destinations = Destination.objects.all()[:4]
    active_headers = Header.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'index.html', {
        'featured_destinations': featured_destinations,
        'active_headers': active_headers
    })

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = authenticate(request, email=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back!")
                return redirect('home')
            else:
                messages.error(request, "Invalid email or password.")
        else:
            messages.error(request, "Invalid form submission.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

@login_required
def feedback_view(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Feedback.objects.create(user=request.user, message=message)
            messages.success(request, "Thank you for your feedback!")
            return redirect('feedback')
        else:
            messages.error(request, "Feedback message cannot be empty.")
    return render(request, 'feedback.html')

def is_staff_user(user):
    return user.is_staff

@user_passes_test(is_staff_user)
def admin_dashboard(request):
    # Enhanced Analytics
    total_revenue = Booking.objects.filter(status='Booked').aggregate(Sum('total_price'))['total_price__sum'] or 0
    today = datetime.now().date()
    yesterday = today - timedelta(days=1)
    
    today_bookings = Booking.objects.filter(created_at__date=today).count()
    yesterday_bookings = Booking.objects.filter(created_at__date=yesterday).count()
    
    # Growth Calculation (Basic)
    if yesterday_bookings > 0:
        growth = ((today_bookings - yesterday_bookings) / yesterday_bookings) * 100
    else:
        growth = 100 if today_bookings > 0 else 0

    context = {
        'destinations': Destination.objects.all(),
        'bookings': Booking.objects.all().order_by('-created_at'),
        'transports': Transport.objects.all(),
        'stays': Stay.objects.all(),
        'feedbacks': Feedback.objects.all().order_by('-created_at'),
        'headers': Header.objects.all().order_by('-created_at'),
        'users_count': User.objects.count(),
        'bookings_count': Booking.objects.count(),
        'destinations_count': Destination.objects.count(),
        'total_revenue': total_revenue,
        'today_bookings': today_bookings,
        'growth': round(growth, 1),
        'all_users': User.objects.all().order_by('-date_joined'),
    }
    return render(request, 'admin_dashboard.html', context)

@user_passes_test(is_staff_user)
def add_destination(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        category = request.POST.get('category')
        rating = request.POST.get('rating')
        description = request.POST.get('description')
        location = request.POST.get('location')
        image = request.FILES.get('image')
        if name and price and category and rating and description and image:
            Destination.objects.create(
                name=name, 
                price=price, 
                category=category, 
                rating=rating, 
                description=description, 
                location=location,
                image=image
            )
            messages.success(request, f"Destination {name} added!")
        else:
            messages.error(request, "Please provide all details and an image file.")
    return redirect('/admin-dashboard/#destinations')

@user_passes_test(is_staff_user)
def add_transport(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        t_type = request.POST.get('type')
        price = request.POST.get('price')
        seats = request.POST.get('available_seats')
        location = request.POST.get('location')
        route = request.POST.get('route')
        Transport.objects.create(name=name, type=t_type, price=price, available_seats=seats, location=location, route=route)
        messages.success(request, f"Transport {name} added!")
    return redirect('/admin-dashboard/#transport')

@user_passes_test(is_staff_user)
def add_stay(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        s_type = request.POST.get('type')
        price = request.POST.get('price_per_night')
        rooms = request.POST.get('available_rooms')
        location = request.POST.get('location')
        Stay.objects.create(name=name, type=s_type, price_per_night=price, available_rooms=rooms, location=location)
        messages.success(request, f"Stay {name} added!")
    return redirect('/admin-dashboard/#stay')

@user_passes_test(is_staff_user)
def add_header(request):
    if request.method == 'POST':
        heading = request.POST.get('heading')
        subheading = request.POST.get('subheading')
        image = request.FILES.get('image')
        if heading and subheading and image:
            Header.objects.create(heading=heading, subheading=subheading, image=image)
            messages.success(request, "New home page header added!")
        else:
            messages.error(request, "Please provide heading, subheading and an image.")
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def delete_destination(request, dest_id):
    destination = Destination.objects.get(id=dest_id)
    destination.delete()
    messages.success(request, "Destination deleted successfully.")
    return redirect('/admin-dashboard/#destinations')

@user_passes_test(is_staff_user)
def delete_transport(request, transport_id):
    transport = Transport.objects.get(id=transport_id)
    transport.delete()
    messages.success(request, "Transport deleted successfully.")
    return redirect('/admin-dashboard/#transport')

@user_passes_test(is_staff_user)
def delete_stay(request, stay_id):
    stay = Stay.objects.get(id=stay_id)
    stay.delete()
    messages.success(request, "Stay deleted successfully.")
    return redirect('/admin-dashboard/#stay')

@user_passes_test(is_staff_user)
def delete_header(request, header_id):
    header = Header.objects.get(id=header_id)
    header.delete()
    messages.success(request, "Header deleted successfully.")
    return redirect('/admin-dashboard/#headers')

@user_passes_test(is_staff_user)
def toggle_header_status(request, header_id):
    header = Header.objects.get(id=header_id)
    header.is_active = not header.is_active
    header.save()
    status = "activated" if header.is_active else "deactivated"
    messages.success(request, f"Header {status} successfully.")
    return redirect('/admin-dashboard/#headers')

@user_passes_test(is_staff_user)
def delete_user(request, user_id):
    user = User.objects.get(id=user_id)
    if not user.is_staff:
        user.delete()
        messages.success(request, "User deleted successfully.")
    else:
        messages.error(request, "Cannot delete staff user.")
    return redirect('/admin-dashboard/#users')

@user_passes_test(is_staff_user)
def delete_feedback(request, feedback_id):
    feedback = Feedback.objects.get(id=feedback_id)
    feedback.delete()
    messages.success(request, "Feedback deleted successfully.")
    return redirect('/admin-dashboard/#feedback')

@user_passes_test(is_staff_user)
def toggle_staff_status(request, user_id):
    user = User.objects.get(id=user_id)
    if user != request.user: # Don't allow toggling own status
        user.is_staff = not user.is_staff
        user.save()
        status = "promoted to Admin" if user.is_staff else "demoted to User"
        messages.success(request, f"User {user.email} {status}.")
    else:
        messages.error(request, "You cannot change your own staff status.")
    return redirect('/admin-dashboard/#users')

@user_passes_test(is_staff_user)
def edit_user(request, user_id):
    user = User.objects.get(id=user_id)
    if request.method == 'POST':
        user.email = request.POST.get('email')
        # We can add more fields if User model has them (like first_name, last_name)
        user.save()
        messages.success(request, f"User {user.email} updated!")
        return redirect('/admin-dashboard/#users')
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def edit_destination(request, dest_id):
    destination = Destination.objects.get(id=dest_id)
    if request.method == 'POST':
        destination.name = request.POST.get('name')
        destination.price = request.POST.get('price')
        destination.category = request.POST.get('category')
        destination.rating = request.POST.get('rating')
        destination.description = request.POST.get('description')
        destination.location = request.POST.get('location')
        if request.FILES.get('image'):
            destination.image = request.FILES.get('image')
        destination.save()
        messages.success(request, f"Destination {destination.name} updated!")
        return redirect('/admin-dashboard/#destinations')
    # Fallback or GET request
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def edit_transport(request, transport_id):
    transport = Transport.objects.get(id=transport_id)
    if request.method == 'POST':
        transport.name = request.POST.get('name')
        transport.type = request.POST.get('type')
        transport.price = request.POST.get('price')
        transport.available_seats = request.POST.get('available_seats')
        transport.location = request.POST.get('location')
        transport.route = request.POST.get('route')
        transport.save()
        messages.success(request, f"Transport {transport.name} updated!")
        return redirect('/admin-dashboard/#transport')
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def edit_stay(request, stay_id):
    stay = Stay.objects.get(id=stay_id)
    if request.method == 'POST':
        stay.name = request.POST.get('name')
        stay.type = request.POST.get('type')
        stay.price_per_night = request.POST.get('price_per_night')
        stay.available_rooms = request.POST.get('available_rooms')
        stay.location = request.POST.get('location')
        stay.save()
        messages.success(request, f"Stay {stay.name} updated!")
        return redirect('/admin-dashboard/#stay')
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def edit_header(request, header_id):
    header = Header.objects.get(id=header_id)
    if request.method == 'POST':
        header.heading = request.POST.get('heading')
        header.subheading = request.POST.get('subheading')
        if request.FILES.get('image'):
            header.image = request.FILES.get('image')
        header.save()
        messages.success(request, "Header updated successfully!")
        return redirect('/admin-dashboard/#headers')
    return redirect('admin_dashboard')
