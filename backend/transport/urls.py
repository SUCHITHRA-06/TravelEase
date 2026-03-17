from django.urls import path
from . import views

urlpatterns = [
    path('', views.transport_view, name='transport'),
    path('search/', views.search_transport, name='search_transport'),
]
