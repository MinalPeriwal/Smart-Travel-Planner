# Smart Weather and Travel Planner

A Django-powered web application that helps users plan trips smartly by analyzing weather predictions, seasonal trends, and suggesting clothing & essentials for their selected destination and dates.

## 🎯 Features

- **User Input Form**: Enter destination, start date, and end date
- **Weather Forecast**: 5-day weather predictions using OpenWeatherMap API
- **Clothing Suggestions**: Smart recommendations based on temperature and weather conditions
- **Seasonal Advice**: Season-specific tips and insights
- **Trip History**: Save and track planned trips (with user authentication)
- **Responsive Design**: Bootstrap-powered responsive interface

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Environment Variables**
   - Copy `.env` file and add your OpenWeatherMap API key:
   ```
   WEATHER_API_KEY=your-openweathermap-api-key-here
   ```
   - Get your free API key from: https://openweathermap.org/api

3. **Run Database Migrations**
   ```bash
   python manage.py migrate
   ```

4. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

5. **Access the Application**
   - Open your browser and go to: http://127.0.0.1:8000

## 🧱 Tech Stack

- **Backend**: Python + Django 4.2.7
- **Frontend**: HTML, CSS, JavaScript, Bootstrap 5
- **API Integration**: OpenWeatherMap API
- **Database**: SQLite (default)
- **Location Services**: GeoPy for geocoding

## 📋 Usage

1. Enter your destination city/country
2. Select your travel start and end dates
3. Click "Get Travel Plan" to receive:
   - 5-day weather forecast
   - Clothing and packing suggestions
   - Seasonal advice and tips
   - Travel highlights

## 🔧 Configuration

The application uses environment variables for configuration:
- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (True/False)
- `WEATHER_API_KEY`: OpenWeatherMap API key

## 📁 Project Structure

```
travel_planner/
├── planner/                 # Main app
│   ├── models.py           # Trip and WeatherData models
│   ├── views.py            # Application views
│   ├── forms.py            # Trip planning form
│   ├── weather_service.py  # Weather API integration
│   └── templates/          # HTML templates
├── travel_planner/         # Project settings
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## 🌟 Key Components

- **Weather Service**: Integrates with OpenWeatherMap API for weather data
- **Smart Suggestions**: Algorithm-based clothing recommendations
- **Responsive UI**: Mobile-friendly Bootstrap interface
- **User Management**: Optional user accounts for trip history

## 🔮 Future Enhancements

- Interactive maps integration
- More detailed travel highlights
- Weather alerts and notifications
- Social sharing features
- Multi-language support