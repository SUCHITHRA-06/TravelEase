from django.contrib import admin
from .models import Stay

@admin.register(Stay)
class StayAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'price_per_night', 'available_rooms')
