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
    path('admin-dashboard/add-header/', views.add_header, name='add_header'),
    path('admin-dashboard/delete-destination/<int:dest_id>/', views.delete_destination, name='delete_destination'),
    path('admin-dashboard/delete-transport/<int:transport_id>/', views.delete_transport, name='delete_transport'),
    path('admin-dashboard/delete-stay/<int:stay_id>/', views.delete_stay, name='delete_stay'),
    path('admin-dashboard/delete-header/<int:header_id>/', views.delete_header, name='delete_header'),
    path('admin-dashboard/toggle-header/<int:header_id>/', views.toggle_header_status, name='toggle_header_status'),
    path('admin-dashboard/delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('admin-dashboard/delete-feedback/<int:feedback_id>/', views.delete_feedback, name='delete_feedback'),
    path('admin-dashboard/edit-destination/<int:dest_id>/', views.edit_destination, name='edit_destination'),
    path('admin-dashboard/edit-transport/<int:transport_id>/', views.edit_transport, name='edit_transport'),
    path('admin-dashboard/edit-stay/<int:stay_id>/', views.edit_stay, name='edit_stay'),
    path('admin-dashboard/edit-header/<int:header_id>/', views.edit_header, name='edit_header'),
    path('admin-dashboard/toggle-staff/<int:user_id>/', views.toggle_staff_status, name='toggle_staff_status'),
    path('admin-dashboard/edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
]
