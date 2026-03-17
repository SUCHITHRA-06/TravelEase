from django.db import models
from django.conf import settings
from destinations.models import Destination

class Booking(models.Model):
    STATUS_CHOICES = [
        ('Booked', 'Booked'),
        ('Cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, null=True, blank=True)
    transport = models.ForeignKey('transport.Transport', on_delete=models.SET_NULL, null=True, blank=True)
    stay = models.ForeignKey('stay.Stay', on_delete=models.SET_NULL, null=True, blank=True)
    transport_type = models.CharField(max_length=100, null=True, blank=True)
    stay_type = models.CharField(max_length=100, null=True, blank=True)
    date = models.DateField()
    passengers = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_fully_paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Booked')
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def pending_amount(self):
        return self.total_price - self.paid_amount

    def __str__(self):
        return f"Booking {self.id} by {self.user.email}"
