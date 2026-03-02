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
        { "name": "Taj Mahal, Agra", "price": 100000, "category": "Heritage", "rating": 4.9, "description": "A symbol of eternal love and breathtaking marble architecture.", "image": "https://www.udantravel.com/upload/udan65410india-best-places-to-visit-agra.jpg" },
        { "name": "India Gate, Delhi", "price": 90000, "category": "Landmark", "rating": 4.7, "description": "A majestic war memorial located in the heart of the capital.", "image": "https://media-cdn.tripadvisor.com/media/attractions-splice-spp-674x446/0f/c5/e8/5c.jpg" },
        { "name": "Red Fort, Delhi", "price": 100000, "category": "Heritage", "rating": 4.6, "description": "A historic fort made of red sandstone, reflecting Mughal grandeur.", "image": "https://static.tripzilla.in/media/1496/conversions/960px-Delhi_Red_fort-w1024.webp" },
        { "name": "Qutab Minar, Delhi", "price": 99000, "category": "Heritage", "rating": 4.5, "description": "The tallest brick minaret in the world, a masterpiece of Indo-Islamic art.", "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/08/b7/1f/31/qutab-minar.jpg?w=1100&h=-1&s=1" },
        { "name": "Jatayu Earth's Center, Kerala", "price": 20000, "category": "Adventure", "rating": 4.8, "description": "A massive bird sculpture offering stunning views and adventure activities.", "image": "https://www.adameshandbook.com/wp-content/uploads/2020/01/jatayu-1.jpg" },
        { "name": "Munnar, Kerala", "price": 14000, "category": "Nature", "rating": 4.9, "description": "Lush green tea plantations and misty mountains in God's Own Country.", "image": "https://s7ap1.scene7.com/is/image/incredibleindia/tea%20gardens-munnar-kerala-hero?qlt=82&ts=1726672841418" },
        { "name": "Hampi, Goa", "price": 40000, "category": "Heritage", "rating": 4.7, "description": "Explore the ancient ruins of the Vijayanagara Empire amidst boulders.", "image": "https://dynamic-media.tacdn.com/media/photo-o/30/44/e7/24/caption.jpg?w=1100&h=800&s=1" },
        { "name": "Kullu Manali, Himachal Pradesh", "price": 70000, "category": "Adventure", "rating": 4.8, "description": "Snow-capped peaks and river rafting in the lap of the Himalayas.", "image": "https://www.gohimalayas.com/images/shimla-manali/shimla-kullu-manali-tour-1.jpg" },
        { "name": "Vagamon, Kerala", "price": 10000, "category": "Nature", "rating": 4.6, "description": "A serene hill station known for its pine forests and glass bridge.", "image": "https://www.treebo.com/blog/wp-content/uploads/2023/12/Vagamon-Glass-Bridge--1024x675.jpg" },
        { "name": "Golden Temple, Amritsar", "price": 90000, "category": "Spiritual", "rating": 4.9, "description": "The holiest shrine of Sikhism, famous for its golden architecture and service.", "image": "https://static.wixstatic.com/media/3417b6_9d136d18669d49d6ae8315c01402a94d~mv2.jpg" },
        { "name": "Pampore, Jammu Kashmir", "price": 50000, "category": "Nature", "rating": 4.7, "description": "Known for its beautiful saffron fields and picturesque landscapes.", "image": "https://wanderon-images.gumlet.io/blogs/new/2024/09/pampore-srinagar.jpg" },
        { "name": "Andaman Nicobar Island", "price": 21000, "category": "Island", "rating": 4.8, "description": "Pristine white-sand beaches and world-class scuba diving spots.", "image": "https://saishishirtours.in/wp-content/uploads/2024/08/Andaman-Islands.webp" },
        { "name": "Dandeli, Karnataka", "price": 10000, "category": "Adventure", "rating": 4.5, "description": "A hub for river rafting, wildlife sightings, and jungle camping.", "image": "https://tourdefarm.in/wp-content/uploads/2021/01/Dandeli-wildlife-sanctuary-1.jpg" },
        { "name": "Hawa Mahal, Rajasthan", "price": 25000, "category": "Heritage", "rating": 4.7, "description": "The 'Palace of Winds' with its unique 953 small windows (jharokhas).", "image": "https://c7.alamy.com/comp/J6326J/hawa-mahal-is-a-beautiful-palace-in-jaipur-pink-city-rajasthan-also-J6326J.jpg" },
        { "name": "Lotus Temple, New Delhi", "price": 60000, "category": "Spiritual", "rating": 4.6, "description": "A Bahá'í House of Worship known for its flowerlike shape.", "image": "https://file.bahai.media/b/b9/Lotus_temple.jpg" },
        { "name": "Isha Temple, Coimbatore", "price": 9000, "category": "Spiritual", "rating": 4.8, "description": "A center for yoga and home to the majestic Adiyogi statue.", "image": "https://reachcoimbatore.com/uploads/images/202508/image_870x_688dd73c86f51.jpg" }
    ]

    for d in dest_data:
        Destination.objects.get_or_create(**d)
    
    # Transport
    trans_data = [
        { "name": "Indigo", "type": "Flight", "price": 5000, "available_seats": 180 },
        { "name": "Rajdhani Express", "type": "Train", "price": 2500, "available_seats": 72 },
        { "name": "Volvo Multi-Axle", "type": "Bus", "price": 1200, "available_seats": 45 }
    ]
    for t in trans_data:
        Transport.objects.get_or_create(**t)

    # Stay
    stay_data = [
        { "name": "Taj Palace", "type": "Hotel", "price_per_night": 15000, "available_rooms": 100 },
        { "name": "Club Mahindra", "type": "Resort", "price_per_night": 8000, "available_rooms": 50 },
        { "name": "Zostel", "type": "Hostel", "price_per_night": 800, "available_rooms": 20 }
    ]
    for s in stay_data:
        Stay.objects.get_or_create(**s)

    print("Seeding complete!")

if __name__ == '__main__':
    seed()
