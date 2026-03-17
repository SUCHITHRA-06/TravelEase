import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travelaease_project.settings')
django.setup()

from destinations.models import Destination
from transport.models import Transport
from stay.models import Stay

def seed():
    # Destinations
    dest_data = [
        { "name": "Taj Mahal, Agra", "price": 100000, "category": "Heritage", "rating": 4.9, "description": "A symbol of eternal love and breathtaking marble architecture.", "image": "https://images.unsplash.com/photo-1564507592333-c60657eea523?q=80&w=800&auto=format&fit=crop" },
        { "name": "India Gate, Delhi", "price": 90000, "category": "Landmark", "rating": 4.7, "description": "A majestic war memorial located in the heart of the capital.", "image": "https://images.unsplash.com/photo-1587474260584-136574528ed5?q=80&w=800&auto=format&fit=crop" },
        { "name": "Red Fort, Delhi", "price": 100000, "category": "Heritage", "rating": 4.6, "description": "A historic fort made of red sandstone, reflecting Mughal grandeur.", "image": "https://images.unsplash.com/photo-1548013146-72479768bbaa?q=80&w=800&auto=format&fit=crop" },
        { "name": "Qutab Minar, Delhi", "price": 99000, "category": "Heritage", "rating": 4.5, "description": "The tallest brick minaret in the world, a masterpiece of Indo-Islamic art.", "image": "https://images.unsplash.com/photo-1524492707947-2f85a215694c?q=80&w=800&auto=format&fit=crop" },
        { "name": "Munnar, Kerala", "price": 14000, "category": "Nature", "rating": 4.9, "description": "Lush green tea plantations and misty mountains in God's Own Country.", "image": "https://images.unsplash.com/photo-1505142109265-d72b5ec63690?q=80&w=800&auto=format&fit=crop" },
        { "name": "Hampi, Karnataka", "price": 40000, "category": "Heritage", "rating": 4.7, "description": "Explore the ancient ruins of the Vijayanagara Empire amidst boulders.", "image": "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?q=80&w=800&auto=format&fit=crop" },
        { "name": "Kullu Manali, Himachal Pradesh", "price": 70000, "category": "Adventure", "rating": 4.8, "description": "Snow-capped peaks and river rafting in the lap of the Himalayas.", "image": "https://images.unsplash.com/photo-1626621341517-bbf3dcee2a1d?q=80&w=800&auto=format&fit=crop" },
        { "name": "Jatayu Earth's Center, Kerala", "price": 14000, "category": "Landmark", "rating": 4.8, "description": "The world's largest bird sculpture set in a stunning eco-park.", "image": "https://images.unsplash.com/photo-1506461883276-594a12b11cf3?q=80&w=800&auto=format&fit=crop" },
        { "name": "Golden Temple, Amritsar", "price": 90000, "category": "Spiritual", "rating": 4.9, "description": "The holiest shrine of Sikhism, famous for its golden architecture and service.", "image": "https://images.unsplash.com/photo-1514222139-b576bb5ce003?q=80&w=800&auto=format&fit=crop" },
        { "name": "Pampore, Jammu Kashmir", "price": 50000, "category": "Nature", "rating": 4.7, "description": "Known for its beautiful saffron fields and picturesque landscapes.", "image": "https://images.unsplash.com/photo-1548013146-72479768bbaa?q=80&w=800&auto=format&fit=crop" },
        { "name": "Andaman Nicobar Island", "price": 21000, "category": "Island", "rating": 4.8, "description": "Pristine white-sand beaches and world-class scuba diving spots.", "image": "https://images.unsplash.com/photo-1589135404023-01062922a632?q=80&w=800&auto=format&fit=crop" },
        { "name": "Dandeli, Karnataka", "price": 10000, "category": "Adventure", "rating": 4.5, "description": "A hub for river rafting, wildlife sightings, and jungle camping.", "image": "https://images.unsplash.com/photo-1624314138470-5a2f24623f10?q=80&w=800&auto=format&fit=crop" },
        { "name": "Hawa Mahal, Rajasthan", "price": 25000, "category": "Heritage", "rating": 4.7, "description": "The 'Palace of Winds' with its unique 953 small windows (jharokhas).", "image": "https://images.unsplash.com/photo-1599661046289-e31887846eac?q=80&w=800&auto=format&fit=crop" },
        { "name": "Lotus Temple, New Delhi", "price": 60000, "category": "Spiritual", "rating": 4.6, "description": "A Bahá'í House of Worship known for its flowerlike shape.", "image": "https://images.unsplash.com/photo-1565353500311-6691469e54d8?q=80&w=800&auto=format&fit=crop" },
        { "name": "Isha Temple, Coimbatore", "price": 9000, "category": "Spiritual", "rating": 4.8, "description": "A center for yoga and home to the majestic Adiyogi statue.", "image": "https://images.unsplash.com/photo-1627845348325-a13f283d5628?q=80&w=800&auto=format&fit=crop" }
    ]

    print("Seeding destinations...")
    for d in dest_data:
        name = d.pop('name')
        Destination.objects.update_or_create(name=name, defaults=d)
    
    # Transport
    trans_data = [
        # Flights
        { "name": "IndiGo 6E-202", "type": "Flight", "price": 4500, "available_seats": 180, "from_location": "Delhi", "to_location": "Mumbai", "route": "Delhi → Mumbai" },
        { "name": "Air India AI-101", "type": "Flight", "price": 6200, "available_seats": 150, "from_location": "Mumbai", "to_location": "Bangalore", "route": "Mumbai → Bangalore" },
        { "name": "SpiceJet SG-305", "type": "Flight", "price": 3800, "available_seats": 180, "from_location": "Bangalore", "to_location": "Chennai", "route": "Bangalore → Chennai" },
        { "name": "Vistara UK-808", "type": "Flight", "price": 7500, "available_seats": 120, "from_location": "Delhi", "to_location": "Kolkata", "route": "Delhi → Kolkata" },
        { "name": "GoFirst G8-201", "type": "Flight", "price": 5100, "available_seats": 160, "from_location": "Mumbai", "to_location": "Goa", "route": "Mumbai → Goa" },
        # Trains
        { "name": "Rajdhani Express 12951", "type": "Train", "price": 2200, "available_seats": 72, "from_location": "Delhi", "to_location": "Mumbai", "route": "Delhi → Mumbai (Rajdhani)" },
        { "name": "Shatabdi Express 12009", "type": "Train", "price": 1400, "available_seats": 90, "from_location": "Mumbai", "to_location": "Pune", "route": "Mumbai → Pune" },
        { "name": "Duronto Express 12220", "type": "Train", "price": 1800, "available_seats": 80, "from_location": "Kolkata", "to_location": "Delhi", "route": "Kolkata → Delhi" },
        { "name": "Kerala Express 12625", "type": "Train", "price": 1600, "available_seats": 65, "from_location": "Chennai", "to_location": "Trivandrum", "route": "Chennai → Trivandrum" },
        { "name": "Howrah Mail 12809", "type": "Train", "price": 900, "available_seats": 110, "from_location": "Chennai", "to_location": "Kolkata", "route": "Chennai → Kolkata" },
        # Buses
        { "name": "VRL Travels A/C Sleeper", "type": "Bus", "price": 900, "available_seats": 45, "from_location": "Bangalore", "to_location": "Mumbai", "route": "Bangalore → Mumbai" },
        { "name": "SRS Travels Volvo", "type": "Bus", "price": 750, "available_seats": 40, "from_location": "Chennai", "to_location": "Bangalore", "route": "Chennai → Bangalore" },
        { "name": "KSRTC Airavat", "type": "Bus", "price": 600, "available_seats": 50, "from_location": "Bangalore", "to_location": "Mysore", "route": "Bangalore → Mysore" },
        { "name": "Orange Tours Express", "type": "Bus", "price": 1100, "available_seats": 35, "from_location": "Delhi", "to_location": "Jaipur", "route": "Delhi → Jaipur" },
        { "name": "Paulo Travels Sleeper", "type": "Bus", "price": 1300, "available_seats": 30, "from_location": "Mumbai", "to_location": "Goa", "route": "Mumbai → Goa" },
    ]
    print("Seeding transport...")
    for t in trans_data:
        name = t.pop('name')
        from transport.models import Transport
        Transport.objects.update_or_create(name=name, defaults=t)

    # Stay
    stay_data = [
        { "name": "Taj Palace", "type": "Hotel", "price_per_night": 15000, "available_rooms": 100 },
        { "name": "Club Mahindra", "type": "Resort", "price_per_night": 8000, "available_rooms": 50 },
        { "name": "Zostel", "type": "Hostel", "price_per_night": 800, "available_rooms": 20 }
    ]
    print("Seeding stays...")
    for s in stay_data:
        Stay.objects.get_or_create(**s)

    # Superuser check (fallback for signal)
    from django.contrib.auth import get_user_model
    User = get_user_model()
    email = 'admin@travelaease.com'
    password = 'Admin@123'
    if not User.objects.filter(email=email).exists():
        print(f"Creating default admin: {email}...")
        User.objects.create_superuser(email=email, password=password)

    print("Seeding complete!")

if __name__ == '__main__':
    seed()

