from django.urls import path
from channels.routing import URLRouter
from apps.bangla_stt.routing import websocket_urlpatterns as stt_ws

websocket_urlpatterns = [
    path("ws/stt/", URLRouter(stt_ws)),
]