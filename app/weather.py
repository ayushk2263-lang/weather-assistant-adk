import json
from urllib.request import urlopen
from urllib.parse import urlencode
from datetime import datetime
from zoneinfo import ZoneInfo

def fetch(url, params):
    with urlopen(url+'?'+urlencode(params), timeout=12) as response:
        return json.load(response)

def locate(city):
    data=fetch('https://geocoding-api.open-meteo.com/v1/search', {'name':city,'count':5,'language':'en','format':'json'})
    if not data.get('results'): raise ValueError('City not found. Try a nearby city.')
    return data['results'][0]

def weather(city):
    p=locate(city)
    d=fetch('https://api.open-meteo.com/v1/forecast', {'latitude':p['latitude'],'longitude':p['longitude'],'timezone':'auto','current':'temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,precipitation,is_day,wind_direction_10m','hourly':'temperature_2m,precipitation_probability','daily':'sunrise,sunset,weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max','forecast_days':7})
    return {'location':p['name']+', '+p.get('country',''),'timezone':d['timezone'],'local_time':datetime.now(ZoneInfo(d['timezone'])).isoformat(),'current':d['current'],'daily':d['daily'],'hourly':d['hourly'],'units':d['current_units']}
