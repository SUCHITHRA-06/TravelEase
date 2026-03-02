from django.urls import path
from . import views

urlpatterns = [
    path('', views.transport_view, name='transport'),
]
