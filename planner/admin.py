from django.contrib import admin
from .models import Trip, WeatherData

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ['destination', 'start_date', 'end_date', 'user', 'created_at']
    list_filter = ['start_date', 'created_at']
    search_fields = ['destination', 'user__username']

@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    list_display = ['trip', 'created_at']
    readonly_fields = ['weather_info', 'clothing_suggestions']