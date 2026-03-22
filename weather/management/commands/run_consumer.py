import json
from django.core.management.base import BaseCommand
from kafka import KafkaConsumer
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

class Command(BaseCommand):
    help = 'Lance le consumer Kafka pour la météo'

    def handle(self, *args, **options):
        channel_layer = get_channel_layer()
        # PAR CELUI-CI (Notez le "de" dans deserializer) :
        consumer = KafkaConsumer(
            'weather_topic',
            bootstrap_servers=['kafka:9092'],
            value_deserializer=lambda m: json.loads(m.decode('utf-8')), # <-- CORRIGÉ
            api_version=(3, 7, 0)
        )

        self.stdout.write(self.style.SUCCESS('🔌 Consumer branché et en attente...'))

        for message in consumer:
            data = message.value
            self.stdout.write(f"📥 Reçu de Kafka: {data['temp']}°C")

            # On envoie la donnée au groupe WebSocket "weather_group"
            async_to_sync(channel_layer.group_send)(
                "weather_group",
                {
                    "type": "weather_message",
                    "message": data
                }
            )