from django.contrib import admin

from .models import Conversation, Message, Memory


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