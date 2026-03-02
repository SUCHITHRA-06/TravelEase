# TravelEase User & Admin Guide

Welcome to **TravelEase**, your premium travel booking companion. This guide provides instructions on how to navigate the site, book your next adventure, and manage the platform.

---

## 🌍 For Travelers

### 1. Creating an Account
- Click the **Register** link in the navigation bar.
- Provide your email and a password (min 8 characters, at least one letter and one digit).
- Once registered, you'll be automatically logged in.

### 2. Finding Your Next Destination
- Use the **Search Bar** in the Hero section of the Home page or on the **Destinations** page to find specific places.
- Browse destinations by category: **Beach**, **Mountain**, **City**, or **Culture**.

### 3. Booking a Trip
- On any destination card, click **Book Now**.
- If you aren't logged in, you'll be prompted to do so.
- Select your **Travel Date**, **Number of Passengers**, preferred **Transport** (Flight, Train, Bus), and **Stay** (Hotel, Resort, Hostel).
- The total amount will update automatically based on the number of passengers.
- Click **Confirm Booking** to finalize.

### 4. Managing Your Trips
- Visit the **My Trips** page (accessible via the navigation bar when logged in).
- View all your upcoming and past bookings.
- You can **Cancel** a booking if needed; this will automatically restore the available seats and rooms to the system.

### 5. Sharing Feedback
- We value your experience! Visit the **Feedback** page to let us know how we're doing.

---

## 🛠️ For Administrators

The Admin Dashboard is the central hub for managing TravelEase content and tracking performance.

### 1. Accessing the Admin Dashboard
- **Prerequisite**: You must have an account with "Staff" status.
- **Direct Link**: Navigate to `http://127.0.0.1:8000/admin_dashboard/`.
- **Navigation**: If you are a staff user, a link to the "Dashboard" will appear in the main navigation bar.

#### How to create a Staff/Superuser account:
If you don't have an admin account yet, run the following command in your terminal:
```powershell
python manage.py createsuperuser
```
Follow the prompts to set your email and password. This account will have full access to the dashboard.

### 2. Managing Content
From the Dashboard, you can:
- **Add New Destinations**: Provide a name, price, category, rating, description, and an image URL.
- **Manage Transport & Stays**: Add new flights, hotels, etc., with their respective capacities.
- **Monitor Bookings**: View a real-time list of all user bookings.
- **Review Feedback**: Read messages sent by travelers.

### 3. Real-time Capacity Tracking
TravelEase automatically manages inventory:
- When a user books a **Flight**, the `Available Seats` for that transport type are decremented.
- When a user books a **Hotel**, the `Available Rooms` for that stay type are decremented.
- Cancellations automatically restore these counts, preventing overbooking.

---

## 🆘 Troubleshooting
- **Images not loading?** Ensure you've provided a valid URL in the Admin Dashboard.
- **Login issues?** Check that you're using the correct email and that your password meets the minimum requirements.
- **Dashboard inaccessible?** Double-check that your user account has `is_staff` set to `True` in the Django Admin (`/admin/`).
