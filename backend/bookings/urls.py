from django.urls import path
from . import views

urlpatterns = [
    path('trips/', views.my_trips, name='trips'),
    path('book/', views.book_destination, name='book_destination'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('edit/<int:booking_id>/', views.edit_booking, name='edit_booking'),
    path('book/transport/', views.book_transport, name='book_transport'),
    path('book/stay/', views.book_stay, name='book_stay'),
    path('pay-remaining/<int:booking_id>/', views.pay_remaining, name='pay_remaining'),
    path('collect-cash/<int:booking_id>/', views.collect_cash, name='collect_cash'),
]
