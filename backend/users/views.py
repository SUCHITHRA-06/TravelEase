from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from destinations.models import Destination
from bookings.models import Booking
from transport.models import Transport
from stay.models import Stay
from .models import Feedback, User
from .forms import LoginForm, RegisterForm

def home(request):
    featured_destinations = Destination.objects.all()[:4]
    return render(request, 'index.html', {'featured_destinations': featured_destinations})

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
    # Features: Add/Edit/Delete Destination, View All Bookings, Cancel Bookings, Add Transport/Stay, View Feedback
    context = {
        'destinations': Destination.objects.all(),
        'bookings': Booking.objects.all().order_by('-created_at'),
        'transports': Transport.objects.all(),
        'stays': Stay.objects.all(),
        'feedbacks': Feedback.objects.all().order_by('-created_at'),
        'users_count': User.objects.count(),
        'bookings_count': Booking.objects.count(),
        'destinations_count': Destination.objects.count(),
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
        image = request.POST.get('image')
        if name and price and category and rating and description and image:
            Destination.objects.create(name=name, price=price, category=category, rating=rating, description=description, image=image)
            messages.success(request, f"Destination {name} added!")
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def add_transport(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        t_type = request.POST.get('type')
        price = request.POST.get('price')
        seats = request.POST.get('available_seats')
        Transport.objects.create(name=name, type=t_type, price=price, available_seats=seats)
        messages.success(request, f"Transport {name} added!")
    return redirect('admin_dashboard')

@user_passes_test(is_staff_user)
def add_stay(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        s_type = request.POST.get('type')
        price = request.POST.get('price_per_night')
        rooms = request.POST.get('available_rooms')
        Stay.objects.create(name=name, type=s_type, price_per_night=price, available_rooms=rooms)
        messages.success(request, f"Stay {name} added!")
    return redirect('admin_dashboard')
