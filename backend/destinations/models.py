from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    rating = models.FloatField()
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/')
    location = models.CharField(max_length=255, default='Unknown')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def image_url(self):
        if self.image:
            name = str(self.image.name)
            if name.startswith(('http://', 'https://', 'http:/', 'https:/')):
                if name.startswith('https:/') and not name.startswith('https://'):
                    return name.replace('https:/', 'https://', 1)
                if name.startswith('http:/') and not name.startswith('http://'):
                    return name.replace('http:/', 'http://', 1)
                return name
            return self.image.url
        return "/static/images/placeholder.jpg"
