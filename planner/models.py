from django.db import models
from django.contrib.auth.models import User

class Trip(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    destination = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.destination} ({self.start_date} to {self.end_date})"

class WeatherData(models.Model):
    trip = models.OneToOneField(Trip, on_delete=models.CASCADE)
    weather_info = models.JSONField()
    clothing_suggestions = models.JSONField()
    seasonal_advice = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)