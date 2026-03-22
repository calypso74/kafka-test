import requests
import time
import json
from kafka import KafkaProducer

# Configuration Kafka
producer = KafkaProducer(
    bootstrap_servers=['kafka:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    api_version=(3, 7, 0)
)

def get_open_meteo_data():
    # Coordonnées de Chexbres, Suisse
    lat, lon = 46.48, 6.77
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    try:
        res = requests.get(url, timeout=10)
        if res.status_code == 200:
            data = res.json()
            current = data.get('current_weather', {})
            return {
                "station": "Chexbres (Open-Meteo)",
                "temp": current.get('temperature'),
                "unit": "°C",
                "time": current.get('time')
            }
        else:
            print(f"Erreur Open-Meteo: {res.status_code}")
    except Exception as e:
        print(f"Erreur réseau: {e}")
    return None

print("🚀 Producer démarré avec Open-Meteo...")

while True:
    weather = get_open_meteo_data()
    if weather:
        print(f"📡 Envoi Kafka : {weather['temp']}°C à Chexbres")
        producer.send('weather_topic', weather)
    else:
        print("❌ Impossible de récupérer les données.")

    time.sleep(30) # On peut rafraîchir plus souvent avec Open-Meteo