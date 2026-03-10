from django.urls import path
from .consumers import SpeechConsumer

websocket_urlpatterns = [
    path("stream/", SpeechConsumer.as_asgi()),
]