import requests
from django.conf import settings
from geopy.geocoders import Nominatim
from datetime import datetime

class WeatherService:
    def __init__(self):
        self.api_key = settings.WEATHER_API_KEY
        self.base_url = "http://api.openweathermap.org/data/2.5"
        self.geolocator = Nominatim(user_agent="travel_planner")
    
    def get_coordinates(self, location):
        try:
            location_data = self.geolocator.geocode(location, timeout=10)
            if location_data:
                return location_data.latitude, location_data.longitude
        except Exception as e:
            print(f"Geocoding error for {location}: {e}")
        return None, None
    
    def get_weather_forecast(self, location, days=5):
        if not self.api_key:
            return self._get_mock_weather_data(location)
        
        lat, lon = self.get_coordinates(location)
        if not lat or not lon:
            return self._get_mock_weather_data(location)
        
        url = f"{self.base_url}/forecast"
        params = {
            'lat': lat,
            'lon': lon,
            'appid': self.api_key,
            'units': 'metric',
            'cnt': 40
        }
        
        try:
            response = requests.get(url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                return self._get_mock_weather_data(location)
        except Exception as e:
            return self._get_mock_weather_data(location)
    
    def _get_mock_weather_data(self, location):
        from datetime import datetime, timedelta
        import random
        
        mock_data = {
            'city': {'name': location.split(',')[0].strip()},
            'list': []
        }
        
        base_time = datetime.now()
        for i in range(40):
            forecast_time = base_time + timedelta(hours=i*3)
            temp = random.randint(15, 25)
            
            mock_data['list'].append({
                'dt': int(forecast_time.timestamp()),
                'main': {
                    'temp': temp,
                    'temp_min': temp - 2,
                    'temp_max': temp + 2
                },
                'weather': [{
                    'description': random.choice(['clear sky', 'few clouds', 'scattered clouds', 'light rain']),
                    'icon': random.choice(['01d', '02d', '03d', '10d'])
                }]
            })
        
        return mock_data
    
    def get_trip_weather_summary(self, weather_data):
        if not weather_data or 'list' not in weather_data:
            return None
            
        temps = [item['main']['temp'] for item in weather_data['list']]
        conditions = [item['weather'][0]['description'] for item in weather_data['list']]
        
        return {
            'avg_temp': sum(temps) / len(temps),
            'min_temp': min(temps),
            'max_temp': max(temps),
            'conditions': conditions
        }
    
    def get_clothing_suggestions(self, weather_summary):
        if not weather_summary:
            return ['Check weather conditions before packing']
            
        suggestions = []
        min_temp = weather_summary['min_temp']
        max_temp = weather_summary['max_temp']
        conditions = weather_summary['conditions']
        
        if min_temp < 0:
            suggestions.extend(['Heavy winter coat', 'Thermal underwear', 'Warm boots', 'Gloves', 'Winter hat'])
        elif min_temp < 10:
            suggestions.extend(['Warm jacket', 'Sweater', 'Long pants', 'Closed shoes'])
        elif min_temp < 20:
            suggestions.extend(['Light jacket', 'Long pants', 'Comfortable shoes'])
        
        if max_temp > 25:
            suggestions.extend(['T-shirts', 'Shorts', 'Light clothing', 'Sunscreen', 'Sunglasses', 'Sun hat'])
        elif max_temp > 15:
            suggestions.extend(['Light shirts', 'Comfortable pants'])
            
        condition_text = ' '.join(conditions).lower()
        if 'rain' in condition_text:
            suggestions.append('Raincoat or umbrella')
        if 'snow' in condition_text:
            suggestions.append('Waterproof boots')
        if 'cloud' in condition_text:
            suggestions.append('Light layers')
            
        return list(set(suggestions))
    
    def get_seasonal_advice(self, location, month, weather_summary=None):
        lat, lon = self.get_coordinates(location)
        
        # Enhanced hemisphere and climate zone detection
        if lat is None:
            lat = 0  # Default to equator if coordinates not found
            
        is_southern_hemisphere = lat < 0
        is_tropical = abs(lat) < 23.5  # Between Tropics of Cancer and Capricorn
        is_polar = abs(lat) > 66.5     # Arctic/Antarctic circles
        
        # Determine season based on hemisphere and latitude
        if is_tropical:
            # Tropical regions have wet/dry seasons instead of traditional seasons
            wet_months = [5, 6, 7, 8, 9, 10] if lat > 0 else [11, 12, 1, 2, 3, 4]
            season = "Wet Season" if month in wet_months else "Dry Season"
        elif is_southern_hemisphere:
            seasons = {
                (6, 7, 8): "Winter",
                (9, 10, 11): "Spring", 
                (12, 1, 2): "Summer",
                (3, 4, 5): "Autumn"
            }
            season = next((s for months, s in seasons.items() if month in months), "Unknown")
        else:
            seasons = {
                (12, 1, 2): "Winter",
                (3, 4, 5): "Spring", 
                (6, 7, 8): "Summer",
                (9, 10, 11): "Autumn"
            }
            season = next((s for months, s in seasons.items() if month in months), "Unknown")
        
        # Build advice based on location characteristics
        advice_parts = [f"Season: {season}"]
        
        # Add climate-specific advice
        if is_tropical:
            if season == "Wet Season":
                advice_parts.append("Expect frequent rainfall and high humidity")
            else:
                advice_parts.append("Dry weather with warm temperatures")
        elif is_polar:
            advice_parts.append("Extreme weather conditions - prepare for harsh climate")
        
        # Add weather-specific advice
        if weather_summary:
            avg_temp = weather_summary['avg_temp']
            conditions = ' '.join(weather_summary['conditions']).lower()
            
            if avg_temp > 30:
                advice_parts.append("Very hot weather - stay hydrated and seek shade")
            elif avg_temp < 5:
                advice_parts.append("Very cold weather - dress in layers and stay warm")
            elif abs(weather_summary['max_temp'] - weather_summary['min_temp']) > 15:
                advice_parts.append("Large temperature variations - pack versatile clothing")
            
            if 'rain' in conditions:
                advice_parts.append("Rainy weather expected - waterproof gear recommended")
            if 'clear' in conditions:
                advice_parts.append("Clear skies expected - perfect for outdoor activities")
        
        # Add location-specific tips
        location_lower = location.lower()
        if any(term in location_lower for term in ['coast', 'beach', 'island']):
            advice_parts.append("Coastal location - bring sun protection and light layers")
        elif any(term in location_lower for term in ['mountain', 'hill', 'alps']):
            advice_parts.append("Mountain area - temperatures drop with altitude")
        elif 'desert' in location_lower:
            advice_parts.append("Desert climate - expect extreme temperature variations")
        
        return ". ".join(advice_parts) + "."