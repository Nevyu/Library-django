import json
import logging
from channels.generic.websocket import AsyncWebsocketConsumer
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model

from .models import ChatGroup, GroupMessage

logger = logging.getLogger(__name__)

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        try:
            self.user = self.scope['user']
            self.chatroom_name = self.scope['url_route']['kwargs']['chatroom_name']
            logger.info(f"User {self.user} connecting to chat {self.chatroom_name}")

            # Получаем чат-группу
            self.nevchat = await database_sync_to_async(get_object_or_404)(ChatGroup, group_name=self.chatroom_name)

            # Добавляем пользователя в группу канала
            await self.channel_layer.group_add(
                self.chatroom_name,
                self.channel_name
            )

            await self.accept()
            logger.info(f"User {self.user} successfully connected to chat {self.chatroom_name}")
        except Exception as e:
            logger.error(f"Error in connect: {str(e)}")
            raise

    async def disconnect(self, close_code):
        try:
            # Отключение пользователя от группы
            await self.channel_layer.group_discard(
                self.chatroom_name,
                self.channel_name
            )
            logger.info(f"User {self.user} disconnected from chat {self.chatroom_name}")
        except Exception as e:
            logger.error(f"Error in disconnect: {str(e)}")

    async def receive(self, text_data):
        try:
            logger.info(f"Received raw data: {text_data}")
            data = json.loads(text_data)
            body = data.get('body', '')
            logger.info(f"Parsed message from {self.user}: {body}")

            if not body:
                logger.warning("Empty message received")
                return

            # Сохраняем сообщение в БД
            message = await database_sync_to_async(GroupMessage.objects.create)(
                body=body,
                author=self.user,
                group=self.nevchat
            )
            logger.info(f"Message saved to database with ID: {message.id}")

            # Готовим контекст для рендера HTML-сообщения
            context = {
                "msg": message,
                "request": self.scope
            }

            # Рендерим HTML сообщение
            html = render_to_string("main/partials/chat_messages_p.html", context)
            wrapped_html = f'<template hx-swap-oob="beforeend:#chat-box">{html}</template>'
            await self.channel_layer.group_send(
                self.chatroom_name,
                {
                    'type': 'chat_message',
                    'html': wrapped_html,
                }
            )
            logger.info(f"Rendered HTML for message: {html}")

            # Отправляем сообщение всем участникам чата
            await self.channel_layer.group_send(
                self.chatroom_name,
                {
                    'type': 'chat_message',
                    'html': html
                }
            )
            logger.info(f"Message sent to group {self.chatroom_name}")
        except Exception as e:
            logger.error(f"Error in receive: {str(e)}")
            raise

    async def chat_message(self, event):
        try:
            # Отправляем HTML напрямую
            await self.send(text_data=event['html'])
            logger.info(f"Message sent to client: {event['html']}")
        except Exception as e:
            logger.error(f"Error in chat_message: {str(e)}")
            raise
