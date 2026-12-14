import requests

def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
		"latitude": latitude,
		"longitude": longitude,
		"current": "temperature_2m,wind_speed_10m",
	}

    response = requests.get(url, params=params, timeout=10)
    data = response.json()
    return data['current']

def find_city(name):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    response = requests.get(
    url,
    params={"name": name, "count": 1, "language": "ru"},
    timeout=10
    )
    data = response.json()
    
    results = data.get("results")
    if not results:
        return None
    
    city = results[0]
    return city['name'], city['latitude'], city['longitude']
    

def main():
    city_name = input("Город: ")
    
    try:
        result = find_city(city_name)
        if result is None:
            print("Город не найден!")
            return
            
        name, latitude, longitude = result
        weather = get_weather(latitude, longitude)
    except requests.exceptions.RequestException:
        print("Нет соединения с интернетом!")
        return
    
    print(f"Погода в городе: {name}")
    print(f"Температура: {weather['temperature_2m']}")
    print(f"Ветер: {weather['wind_speed_10m']}")

if __name__ == "__main__":
    main()
