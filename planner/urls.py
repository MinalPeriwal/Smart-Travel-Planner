from django.urls import path
from . import views, auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('result/', views.trip_result, name='trip_result'),
    path('save-trip/', views.save_trip, name='save_trip'),
    path('saved-trip/<int:trip_id>/', views.saved_trip_result, name='saved_trip_result'),
    path('my-trips/', views.my_trips, name='my_trips'),
    path('delete-trip/<int:trip_id>/', views.delete_trip, name='delete_trip'),
    path('register/', auth_views.register_view, name='register'),
    path('profile/', auth_views.profile_view, name='profile'),
]