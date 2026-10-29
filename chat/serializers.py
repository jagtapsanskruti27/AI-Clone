from rest_framework import serializers

from .models import Conversation, Message, Memory, Notification

class ConversationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Conversation
        fields = [
            "id",
            "title",
            "created_at",
            "updated_at",
        ]

class MessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Message
        fields = [
            "id",
            "conversation",
            "sender",
            "message_type",
            "content",
            "created_at",
        ]

class MemorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Memory
        fields = [
    "id",
    "category",
    "content",
    "created_at",
    "updated_at",
]


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            "id",
            "title",
            "message",
            "notification_type",
            "is_read",
            "created_at",
        ]