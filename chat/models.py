from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Conversation(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="conversations"
    )

    title = models.CharField(
        max_length=200,
        default="New Conversation"
    )

    created_at=models.DateTimeField(
        auto_now_add=True
    )

    updated_at=models.DateTimeField(
            auto_now_add=True
        )

    def __str__(self):
        return self.title


class Message(models.Model):
    MESSAGE_TYPES = (
        ("user", "User"),
        ("assistant", "Assistant"),
    )

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name="messages"
    )

    sender = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="chat_messages"
    )

    message_type = models.CharField(
        max_length=20,
        choices=MESSAGE_TYPES,  
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.message_type}: {self.content[:50]}"
    

class Memory(models.Model):

    CATEGORY_CHOICES = [
        ("personal", "Personal"),
        ("education", "Education"),
        ("preference", "Preference"),
        ("technical", "Technical"),
        ("goal", "Goal"),
        ("other", "Other"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="memories"
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="other"
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.content[:50]


import os
from django.conf import settings

def document_upload_path(instance, filename):
    # Store documents in a user-specific folder.
    return f"documents/user_{instance.user_id}/{filename}"


class Document(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="uploaded_documents",
    )

    title = models.CharField(max_length=255)

    file = models.FileField(
        upload_to=document_upload_path,
    )

    extracted_text = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ImageDocument(models.Model):
    user = models.ForeignKey(
        User,
        on_delete = models.CASCADE
    )

    image = models.ImageField(
        upload_to="ai_images/"
    )

    title = models.CharField(
        max_length = 255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

class Notification(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    title = models.CharField(max_length=200)

    message = models.TextField()

    notification_type = models.CharField(
        max_length=50,
        default="general"
    )

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title