import json
import asyncio
from channels.generic.websocket import AsyncWebsocketConsumer
from aiokafka import AIOKafkaConsumer

class WeatherConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        self.kafka_task = asyncio.create_task(self.consume_kafka())

    async def consume_kafka(self):
        consumer = AIOKafkaConsumer(
            'weather_topic',
            bootstrap_servers='kafka:9092',
            group_id="django_web_group"
        )
        await consumer.start()
        try:
            async for msg in consumer:
                data = json.loads(msg.value)
                await self.send(text_data=json.dumps(data))
        finally:
            await consumer.stop()

    async def disconnect(self, close_code):
        self.kafka_task.cancel()