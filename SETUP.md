# TravelEase – Setup & Complete Working Guide

This document describes the project, all fixes applied, commands to run, and the full URL reference.

---

## 1. Project Overview

**TravelEase** is a Django-based travel booking app with:

- **Users** – Email-based auth, registration, login, logout, feedback
- **Destinations** – List, search, book
- **Bookings** – Book destination with transport + stay, view My Trips, cancel
- **Transport** – List transport options (Flight, Train, Bus)
- **Stay** – List stays (Hotel, Resort, Hostel)
- **Admin dashboard** (staff only) – Add destinations/transport/stay, view bookings & feedback, cancel bookings

---

## 2. Commands to Run

All commands assume you are in the project root `c:\Users\sajit\Desktop\project` unless stated otherwise.

### One-time setup (PowerShell)

```powershell
# From project root
cd backend

# Create virtual environment (recommended)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install django sqlparse tzdata asgiref

# Migrations
python manage.py makemigrations users destinations bookings transport stay
python manage.py migrate

# Seed data (destinations, transport, stays)
python manage.py shell
# In shell:
# from destinations.models import Destination
# from transport.models import Transport
# from stay.models import Stay
# ... run seed_data logic, or:
exit
python seed_data.py

# Create superuser (for admin + admin dashboard)
python manage.py createsuperuser
# Use email (e.g. admin@travelaease.com) and password.
# Or use the default admin from signals: admin@travelaease.com / Admin@123 if migrations were run.
```

### Using the provided script

```powershell
# From project root (e.g. c:\Users\sajit\Desktop\project)
.\start.ps1
```

This installs Django, runs migrations, seeds data, and starts the server.

### Run server manually

```powershell
cd backend
python manage.py runserver
```

- **Site URL:** **http://127.0.0.1:8000/**
- **Django admin:** **http://127.0.0.1:8000/admin/**

---

## 3. URL Reference (Routes)

Base: `http://127.0.0.1:8000`

| URL path | Name | Description |
|----------|------|-------------|
| `/` | `home` | Home page, featured destinations |
| `/login/` | `login` | Login form (GET/POST) |
| `/register/` | `register` | Registration (GET/POST) |
| `/logout/` | `logout` | Logout (POST) |
| `/feedback/` | `feedback` | Feedback form (login required) |
| `/admin-dashboard/` | `admin_dashboard` | Admin overview (staff only) |
| `/admin-dashboard/add-destination/` | `add_destination` | Add destination (POST, staff) |
| `/admin-dashboard/add-transport/` | `add_transport` | Add transport (POST, staff) |
| `/admin-dashboard/add-stay/` | `add_stay` | Add stay (POST, staff) |
| `/destinations/` | `destinations` | All destinations; `?q=...` for search |
| `/bookings/trips/` | `trips` | My Trips (login required) |
| `/bookings/book/` | `book_destination` | Submit booking (POST, login required) |
| `/bookings/cancel/<id>/` | `cancel_booking` | Cancel booking (POST) |
| `/transport/` | `transport` | Transport list |
| `/stay/` | `stay` | Stay list |
| `/admin/` | — | Django admin |

### URL changes (what was fixed / clarified)

- No URL paths were renamed. The app uses the routes above.
- **Search:** Home “Explore Now” and destinations search use **`/destinations/?q=<term>`**; the backend now filters by name, category, and description.

---

## 4. Errors Fixed & Changes Made

### 4.1 Settings

- **ALLOWED_HOSTS** was `[]`, which can cause “Invalid HTTP_HOST” in some setups. Set to `['127.0.0.1', 'localhost']`.
- **STATIC_ROOT** was missing while `urls.py` referenced it in DEBUG. Added `STATIC_ROOT = BASE_DIR / 'staticfiles'`. Removed the extra static-serving line in `urls.py` so in DEBUG, Django serves static from `STATICFILES_DIRS` as usual.

### 4.2 Destinations template (destinations.html)

- **Broken template syntax:** `id: { { dest.id } }` (and similar for `price`, `rating`) had spaces inside the Django tags, so the page could break or show wrong data. Fixed to `{{ dest.id }}`, `{{ dest.price }}`, `{{ dest.rating }}`.
- **Unified booking:** Booking modal and `openBooking()` were only on the destinations page, so “Book” on the **home** page threw a JavaScript error. The booking modal is now in **base.html**, and **script.js** defines a global `openBooking(destId)` so “Book” works from both Home and Destinations. Destinations page still uses `destinationsData` and pushes it into `destinations` for the global modal.

### 4.3 Feedback form

- **Removed redundant field:** The “Full Name / Email” readonly field was removed; the user is already identified by the session, so the form now only has the message textarea.

### 4.4 Destinations search

- **Backend search:** The destinations view now respects the `q` query parameter and filters by name, category, and description using Django `Q` objects (OR).

### 4.5 Admin add-destination

- **Validation:** Added a simple check so destination is only created when required POST fields (name, price, category, rating, description, image) are present.

---

## 5. Unwanted Fields Removed

- **Feedback page:** Removed the display-only “Full Name / Email” input; the form now only has “Your Experience” (message).

No other “unwanted” fields were identified in models or main forms; the rest of the app was left as-is.

---

## 6. End-to-End Working Checklist

1. **Setup**
   - From project root: run `.\start.ps1` or run the commands in **Section 2**.
   - Open **http://127.0.0.1:8000/**.

2. **Guest**
   - Browse Home, Destinations, Transport, Stay.
   - Use “Explore Now” or **/destinations/?q=...** for search.
   - Click “Book” on a destination → login modal or toast if not logged in.

3. **User**
   - Register at **/register/**.
   - Log in at **/login/** (or via modal).
   - Submit feedback at **/feedback/**.
   - Book from Home or Destinations (transport, stay, date, passengers) → redirect to **/bookings/trips/**.
   - Cancel a booking from My Trips or Admin dashboard.

4. **Staff**
   - Log in as superuser (e.g. `admin@travelaease.com` / `Admin@123` if created by signal after migrate, or use your `createsuperuser` account).
   - Open **Admin Dashboard** from the nav.
   - Add Destination / Transport / Stay via the quick-add forms.
   - View and cancel bookings, view feedback.

5. **Django admin**
   - **http://127.0.0.1:8000/admin/** for full CRUD on all models.

---

## 7. File Summary

| Area | Files touched |
|------|----------------|
| Settings | `backend/travelaease_project/settings.py` (ALLOWED_HOSTS, STATIC_ROOT) |
| URLs | `backend/travelaease_project/urls.py` (removed invalid static line) |
| Views | `backend/destinations/views.py` (search), `backend/users/views.py` (add_destination check) |
| Templates | `backend/templates/base.html` (booking modal + `USER_LOGGED_IN`), `backend/templates/destinations.html` (syntax + modal removed), `backend/templates/feedback.html` (removed email field) |
| Static | `backend/static/js/script.js` (openBooking, passenger total, global modal support) |

---

You now have a single reference for commands, URLs, and what was fixed and removed. For a quick start, run `.\start.ps1` and open **http://127.0.0.1:8000/**.
