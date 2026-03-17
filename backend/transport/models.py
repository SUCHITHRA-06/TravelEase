from django.db import models

class Transport(models.Model):
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_seats = models.IntegerField()
    location = models.CharField(max_length=255, default='Unknown')
    route = models.CharField(max_length=500, default='Main Route')
    from_location = models.CharField(max_length=255, default='Any')
    to_location = models.CharField(max_length=255, default='Any')

    def __str__(self):
        return f"{self.name} ({self.type})"
