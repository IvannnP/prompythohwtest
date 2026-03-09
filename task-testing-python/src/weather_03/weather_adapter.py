import requests


class WeatherService:
    def get_temperature(self, city: str) -> float:
        raise NotImplementedError


class AccuWeatherService(WeatherService):
    BASE_URL = 'http://dataservice.accuweather.com'

    def __init__(self, api_key: str):
        self.api_key = api_key

    def _get_location_key(self, city: str) -> str:
        url = f'{self.BASE_URL}/locations/v1/cities/search'
        response = requests.get(url, params={'apikey': self.api_key, 'q': city})
        response.raise_for_status()
        data = response.json()
        if not data:
            raise ValueError(f'City not found: {city}')
        return data[0]['Key']

    def get_temperature(self, city: str) -> float:
        location_key = self._get_location_key(city)
        url = f'{self.BASE_URL}/currentconditions/v1/{location_key}'
        response = requests.get(url, params={'apikey': self.api_key})
        response.raise_for_status()
        data = response.json()
        return data[0]['Temperature']['Metric']['Value']


class WeatherAdapter:
    def __init__(self, service: WeatherService):
        self.service = service

    def get_current_temperature(self, city: str) -> float:
        return self.service.get_temperature(city)

    def get_temperature_message(self, city: str, reference_temperature: float) -> str:
        current = self.get_current_temperature(city)
        diff = current - reference_temperature

        if diff > 0:
            return f'It is {diff:.1f} degrees warmer than reference temperature'
        elif diff < 0:
            return f'It is {abs(diff):.1f} degrees colder than reference temperature'
        else:
            return 'Temperature is the same as reference temperature'
