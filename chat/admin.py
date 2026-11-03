from django.contrib import admin

from .models import Conversation, Message, Memory, Notification


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "user",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "title",
        "user__username",
    )

    list_filter = (
        "created_at",
        "updated_at",
    )


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "conversation",
        "message_type",
        "sender",
        "created_at",
    )

    search_fields = (
        "content",
        "conversation__title",
        "sender__username",
    )

    list_filter = (
        "message_type",
        "created_at",
    )

@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "content",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "content",
        "user__username",
    )


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "title", "notification_type", "is_read", "created_at")
    search_fields = ("user__username", "title", "message")
    list_filter = ("notification_type", "is_read", "created_at")
    ordering = ("-created_at",)