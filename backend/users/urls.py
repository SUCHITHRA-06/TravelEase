from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/add-destination/', views.add_destination, name='add_destination'),
    path('admin-dashboard/add-transport/', views.add_transport, name='add_transport'),
    path('admin-dashboard/add-stay/', views.add_stay, name='add_stay'),
]
