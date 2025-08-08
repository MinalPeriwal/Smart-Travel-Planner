from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import TripPlannerForm
from .models import Trip, WeatherData
from .weather_service import WeatherService
from .attractions_service import AttractionsService
from datetime import datetime

def home(request):
    if request.method == 'POST':
        form = TripPlannerForm(request.POST)
        if form.is_valid():
            # Don't save to database yet, just get the data
            destination = form.cleaned_data['destination']
            start_date = form.cleaned_data['start_date']
            end_date = form.cleaned_data['end_date']
            
            # Get weather data
            weather_service = WeatherService()
            
            # Check if location exists
            lat, lon = weather_service.get_coordinates(destination)
            if lat is None or lon is None:
                messages.error(request, f'No such place found: "{destination}". Please enter a valid city name.')
                form = TripPlannerForm()
                return render(request, 'planner/home.html', {'form': form})
            
            weather_data = weather_service.get_weather_forecast(destination)
            
            # Always process weather data (either real or mock)
            weather_summary = weather_service.get_trip_weather_summary(weather_data)
            clothing_suggestions = weather_service.get_clothing_suggestions(weather_summary)
            seasonal_advice = weather_service.get_seasonal_advice(
                destination, 
                start_date.month,
                weather_summary
            )
            
            # Get attractions
            attractions_service = AttractionsService()
            attractions = attractions_service.get_attractions(destination)
            
            # Store all data in session for result page
            request.session['trip_data'] = {
                'destination': destination,
                'start_date': start_date.isoformat(),
                'end_date': end_date.isoformat(),
                'weather_info': weather_data,
                'clothing_suggestions': clothing_suggestions,
                'seasonal_advice': seasonal_advice,
                'attractions': attractions
            }
            
            # Show info message if using mock data
            if not weather_service.api_key:
                messages.info(request, 'Using sample weather data. Add your OpenWeatherMap API key to .env file for real weather data.')
            
            return redirect('trip_result')
    else:
        form = TripPlannerForm()
    
    return render(request, 'planner/home.html', {'form': form})

def trip_result(request):
    trip_data = request.session.get('trip_data')
    if not trip_data:
        messages.error(request, 'No trip data found. Please plan a new trip.')
        return redirect('home')
    
    # Process weather forecast for display
    forecast_list = trip_data['weather_info']['list']
    processed_forecast = []
    seen_dates = set()
    
    for item in forecast_list:
        forecast_datetime = datetime.fromtimestamp(item['dt'])
        date_str = forecast_datetime.strftime('%Y-%m-%d')
        hour = forecast_datetime.hour
        
        if date_str not in seen_dates and (11 <= hour <= 15 or len([d for d in seen_dates]) == 0):
            processed_forecast.append({
                'date': forecast_datetime.date(),
                'temp': round(item['main']['temp']),
                'description': item['weather'][0]['description'].title(),
                'icon': item['weather'][0]['icon']
            })
            seen_dates.add(date_str)
            if len(processed_forecast) >= 5:
                break
    
    if len(processed_forecast) < 5:
        processed_forecast = []
        for item in forecast_list[:40:8]:
            forecast_datetime = datetime.fromtimestamp(item['dt'])
            processed_forecast.append({
                'date': forecast_datetime.date(),
                'temp': round(item['main']['temp']),
                'description': item['weather'][0]['description'].title(),
                'icon': item['weather'][0]['icon']
            })
            if len(processed_forecast) >= 5:
                break
    
    context = {
        'trip_data': trip_data,
        'forecast': processed_forecast,
        'clothing_suggestions': trip_data['clothing_suggestions'],
        'seasonal_advice': trip_data['seasonal_advice'],
        'city': trip_data['weather_info']['city']['name'],
        'attractions': trip_data['attractions'],
        'is_saved': False
    }
    
    return render(request, 'planner/result.html', context)

@login_required
def save_trip(request):
    if request.method == 'POST':
        trip_data = request.session.get('trip_data')
        if not trip_data:
            messages.error(request, 'No trip data to save.')
            return redirect('home')
        
        # Create and save trip
        trip = Trip.objects.create(
            user=request.user,
            destination=trip_data['destination'],
            start_date=trip_data['start_date'],
            end_date=trip_data['end_date']
        )
        
        # Save weather data
        WeatherData.objects.create(
            trip=trip,
            weather_info=trip_data['weather_info'],
            clothing_suggestions=trip_data['clothing_suggestions'],
            seasonal_advice=trip_data['seasonal_advice']
        )
        
        messages.success(request, f'Trip to {trip.destination} saved successfully!')
        return redirect('saved_trip_result', trip_id=trip.id)
    
    return redirect('home')

def saved_trip_result(request, trip_id):
    try:
        trip = Trip.objects.get(id=trip_id)
        weather_data = WeatherData.objects.get(trip=trip)
        
        # Process weather forecast for display
        forecast_list = weather_data.weather_info['list']
        processed_forecast = []
        seen_dates = set()
        
        for item in forecast_list:
            forecast_datetime = datetime.fromtimestamp(item['dt'])
            date_str = forecast_datetime.strftime('%Y-%m-%d')
            hour = forecast_datetime.hour
            
            if date_str not in seen_dates and (11 <= hour <= 15 or len([d for d in seen_dates]) == 0):
                processed_forecast.append({
                    'date': forecast_datetime.date(),
                    'temp': round(item['main']['temp']),
                    'description': item['weather'][0]['description'].title(),
                    'icon': item['weather'][0]['icon']
                })
                seen_dates.add(date_str)
                if len(processed_forecast) >= 5:
                    break
        
        if len(processed_forecast) < 5:
            processed_forecast = []
            for item in forecast_list[:40:8]:
                forecast_datetime = datetime.fromtimestamp(item['dt'])
                processed_forecast.append({
                    'date': forecast_datetime.date(),
                    'temp': round(item['main']['temp']),
                    'description': item['weather'][0]['description'].title(),
                    'icon': item['weather'][0]['icon']
                })
                if len(processed_forecast) >= 5:
                    break
        
        context = {
            'trip': trip,
            'forecast': processed_forecast,
            'clothing_suggestions': weather_data.clothing_suggestions,
            'seasonal_advice': weather_data.seasonal_advice,
            'city': weather_data.weather_info['city']['name'],
            'attractions': [],
            'is_saved': True
        }
        
        return render(request, 'planner/result.html', context)
    except (Trip.DoesNotExist, WeatherData.DoesNotExist):
        messages.error(request, 'Trip data not found.')
        return redirect('home')

@login_required
def my_trips(request):
    trips = Trip.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'planner/my_trips.html', {'trips': trips})

@login_required
def delete_trip(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id, user=request.user)
    if request.method == 'POST':
        destination = trip.destination
        trip.delete()
        messages.success(request, f'Trip to {destination} has been deleted successfully.')
        return redirect('my_trips')
    return render(request, 'planner/confirm_delete.html', {'trip': trip})