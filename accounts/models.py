from django.db import models
from django.contrib.auth.models import User 

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    bio = models.TextField(blank=True)

    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True
    )

    education = models.CharField(
        max_length=200,
        blank=True
    )

    skills = models.CharField(
        max_length=500,
        blank=True
    )

    location = models.CharField(
        max_length=100,
        blank=True
    )

    preferred_language = models.CharField(
        max_length=50,
        default="English"
    )

    response_style = models.CharField(
        max_length=50,
        default="Simple"
    )

    ai_personality = models.CharField(
        max_length=50,
        default="Friendly"
    )

    custom_instructions = models.TextField(
        blank=True
    )

    joined_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user.username