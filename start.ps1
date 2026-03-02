# TravelEase One-Click Setup & Run Script
# This script installs dependencies, runs migrations, seeds the database, and starts the server.

Write-Host "--- TravelEase Project Setup ---" -ForegroundColor Cyan

# 1. Install Django
Write-Host "1. Installing Django and dependencies..."
python -m pip install django sqlparse tzdata asgiref

# 2. Enter backend directory
Set-Location backend

# 3. Create migrations and migrate
Write-Host "2. Running database migrations..."
python manage.py makemigrations users destinations bookings transport stay
python manage.py migrate

# 4. Seed initial data
Write-Host "3. Seeding initial data (Destinations, Transport, Stays)..."
python seed_data.py

# 5. Run Server
Write-Host "4. Starting TravelEase Server..." -ForegroundColor Green
Write-Host "Site will be available at: http://127.0.0.1:8000/"
python manage.py runserver
