import requests

class LOFIntegrationService:
    # Get your free key at openweathermap.org. 
    # If this key is new, it might take 1-2 hours to activate.
    API_KEY = "3699c3e98b0492864b49a5b3f114674a" 
    
    @staticmethod
    def get_reactor_context(city="Malaybalay"):
        # API 1: OpenWeatherMap (Environment Context)
        weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={LOFIntegrationService.API_KEY}&units=metric"
        
        # API 2: RestCountries (Regional Context)
        country_url = "https://restcountries.com/v3.1/name/Philippines"

        try:
            # 1. Call Weather API
            weather_res = requests.get(weather_url)
            
            # REQUIREMENT IV: Handle Invalid Input or API failure
            if weather_res.status_code != 200:
                return {
                    "error": "Weather API Error", 
                    "details": weather_res.json().get('message', 'Check if city name is correct or API key is active.')
                }
            
            weather_data = weather_res.json()

            # 2. Call Country API
            country_res = requests.get(country_url)
            country_data = country_res.json()[0]

            # --- DATA TRANSFORMATION (Requirement III) ---
            # Extracting raw data
            temp = weather_data['main']['temp']
            humidity = weather_data['main']['humidity']
            condition = weather_data['weather'][0]['main']
            
            # Transformation Logic: Bacteria in LOF reactors love 25°C to 35°C
            is_optimal = 25 <= temp <= 35
            
            # Unified JSON structure
            return {
                "system_name": "Smart LOF Reactor",
                "team": "Roa, Acibron, Siglos, Cordova",
                "location_info": {
                    "city": city.capitalize(),
                    "country": country_data['name']['common'],
                    "timezone": country_data['timezones'][0]
                },
                "environment_metrics": {
                    "ambient_temp": f"{temp}°C",
                    "humidity_level": f"{humidity}%",
                    "condition": condition
                },
                "fermentation_analysis": {
                    "status": "Optimal" if is_optimal else "Sub-optimal",
                    "action_required": "None - Maintain current speed" if is_optimal else "Increase insulation/stirring",
                    "efficiency_score": 95 if is_optimal else 60
                }
            }

        except Exception as e:
            # REQUIREMENT IV: Handle General Failures
            return {"error": "External API connection failed", "details": str(e)}