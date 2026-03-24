import pytest
import requests_mock as req_mock
from unittest.mock import MagicMock, patch
from weather_03.weather_adapter import (
    AccuWeatherService,
    WeatherAdapter,
    WeatherService,
)


MOCK_LOCATION_RESPONSE = [{'Key': '12345', 'LocalizedName': 'Moscow'}]
MOCK_CURRENT_CONDITIONS = [
    {'Temperature': {'Metric': {'Value': 20.5, 'Unit': 'C'}}}
]


class TestWeatherService:
    def test_get_temperature_not_implemented(self):
        service = WeatherService()
        with pytest.raises(NotImplementedError):
            service.get_temperature('Moscow')


class TestAccuWeatherService:
    def test_get_temperature(self, requests_mock):
        api_key = 'test_key'
        city = 'Moscow'
        service = AccuWeatherService(api_key)

        requests_mock.get(
            f'{AccuWeatherService.BASE_URL}/locations/v1/cities/search',
            json=MOCK_LOCATION_RESPONSE,
        )
        requests_mock.get(
            f'{AccuWeatherService.BASE_URL}/currentconditions/v1/12345',
            json=MOCK_CURRENT_CONDITIONS,
        )

        temp = service.get_temperature(city)
        assert temp == 20.5

    def test_city_not_found(self, requests_mock):
        service = AccuWeatherService('test_key')
        requests_mock.get(
            f'{AccuWeatherService.BASE_URL}/locations/v1/cities/search',
            json=[],
        )
        with pytest.raises(ValueError, match='City not found'):
            service.get_temperature('UnknownCity')

    def test_http_error_on_location(self, requests_mock):
        service = AccuWeatherService('test_key')
        requests_mock.get(
            f'{AccuWeatherService.BASE_URL}/locations/v1/cities/search',
            status_code=401,
        )
        with pytest.raises(Exception):
            service.get_temperature('Moscow')

    def test_http_error_on_conditions(self, requests_mock):
        service = AccuWeatherService('test_key')
        requests_mock.get(
            f'{AccuWeatherService.BASE_URL}/locations/v1/cities/search',
            json=MOCK_LOCATION_RESPONSE,
        )
        requests_mock.get(
            f'{AccuWeatherService.BASE_URL}/currentconditions/v1/12345',
            status_code=500,
        )
        with pytest.raises(Exception):
            service.get_temperature('Moscow')


class TestWeatherAdapter:
    def setup_method(self):
        self.mock_service = MagicMock(spec=WeatherService)
        self.adapter = WeatherAdapter(self.mock_service)

    def test_get_current_temperature(self):
        self.mock_service.get_temperature.return_value = 15.0
        result = self.adapter.get_current_temperature('Moscow')
        assert result == 15.0
        self.mock_service.get_temperature.assert_called_once_with('Moscow')

    def test_temperature_message_warmer(self):
        self.mock_service.get_temperature.return_value = 25.0
        msg = self.adapter.get_temperature_message('Moscow', 20.0)
        assert 'warmer' in msg
        assert '5.0' in msg

    def test_temperature_message_colder(self):
        self.mock_service.get_temperature.return_value = 10.0
        msg = self.adapter.get_temperature_message('Moscow', 20.0)
        assert 'colder' in msg
        assert '10.0' in msg

    def test_temperature_message_same(self):
        self.mock_service.get_temperature.return_value = 20.0
        msg = self.adapter.get_temperature_message('Moscow', 20.0)
        assert 'same' in msg

    def test_adapter_delegates_to_service(self):
        self.mock_service.get_temperature.return_value = 0.0
        self.adapter.get_current_temperature('Berlin')
        self.mock_service.get_temperature.assert_called_with('Berlin')
