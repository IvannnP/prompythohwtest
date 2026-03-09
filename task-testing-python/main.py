from example1.math_functions import add, is_leap_year, days_in_month
from example2.tree_opener import TreeOpener, remove_empty_dirs
from example3.weather_adapter import AccuWeatherService, WeatherAdapter

if __name__ == '__main__':
    # Example 1
    print('=== Example 1: Math Functions ===')
    print(f'2 + 3 = {add(2, 3)}')
    print(f'2000 is leap: {is_leap_year(2000)}')
    print(f'1900 is leap: {is_leap_year(1900)}')
    print(f'2024 is leap: {is_leap_year(2024)}')
    print(f'Days in Feb 2024: {days_in_month(2024, 2)}')
    print(f'Days in Feb 2023: {days_in_month(2023, 2)}')

    # Example 2
    print('\n=== Example 2: Tree Opener ===')
    opener = TreeOpener('.', with_dir=False)
    files = opener.run()
    for f in files[:5]:
        print(f)
