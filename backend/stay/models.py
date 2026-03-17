from django.db import models

class Stay(models.Model):
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=100)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    available_rooms = models.IntegerField()
    location = models.CharField(max_length=255, default='Unknown')

    def __str__(self):
        return self.name
