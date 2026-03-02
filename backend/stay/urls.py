from django.urls import path
from . import views

urlpatterns = [
    path('', views.stay_view, name='stay'),
]
