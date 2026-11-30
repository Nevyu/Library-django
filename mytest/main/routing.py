from django.urls import path
from .consumers import *

websocket_urlpatterns = [
    path(r'ws/nevchat/<chatroom_name>', ChatConsumer.as_asgi()),
]
