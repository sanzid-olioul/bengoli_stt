import json
import asyncio
from channels.generic.websocket import AsyncWebsocketConsumer
from .tasks import process_audio_task

class SpeechConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        self.full_audio_buffer = bytearray()

    async def receive(self, text_data=None, bytes_data=None):
        if bytes_data:
            self.full_audio_buffer.extend(bytes_data)
            task = process_audio_task.delay(bytes(self.full_audio_buffer))
            while not task.ready():
                await asyncio.sleep(0.1)
            text = task.result
            if not text.startswith("Error:"):
                await self.send(text_data=json.dumps({"text": text}))
            # Note: Errors are skipped from sending to avoid displaying them; log if needed
            else:
                await self.send(text_data=json.dumps({"text": "Error processing audio"}))
    async def disconnect(self, close_code):
        await self.send("Dicsonnected")