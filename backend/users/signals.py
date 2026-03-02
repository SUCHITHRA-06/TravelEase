from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth import get_user_model

@receiver(post_migrate)
def create_default_admin(sender, **kwargs):
    # Check if we are in the users app's migration
    if sender.name == 'users':
        User = get_user_model()
        email = 'admin@travelaease.com'
        password = 'Admin@123'
        
        if not User.objects.filter(email=email).exists():
            User.objects.create_superuser(email=email, password=password)
            print(f"Default admin user created: {email}")
