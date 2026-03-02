from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'destination', 'date', 'status', 'total_price')
    list_filter = ('status', 'date')
    search_fields = ('user__email', 'destination__name')
