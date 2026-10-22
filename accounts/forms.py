from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm  

from .models import Profile
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

class ProfileForm(forms.ModelForm):

    preferred_language = forms.ChoiceField(
        choices=[
            ("English", "English"),
            ("Hindi", "Hindi"),
            ("Marathi", "Marathi"),
        ]
    )

    response_style = forms.ChoiceField(
        choices=[
            ("Simple", "Simple"),
            ("Detailed", "Detailed"),
            ("Concise", "Concise"),
            ("Step-by-step", "Step-by-step"),
            ("Professional", "Professional"),
        ]
    )

    ai_personality = forms.ChoiceField(
        choices=[
            ("Friendly", "Friendly"),
            ("Teacher", "Teacher"),
            ("Mentor", "Mentor"),
            ("Professional", "Professional"),
            ("Casual", "Casual"),
        ]
    )

    class Meta:
        model = Profile

        fields = [
            "bio",
            "profile_picture",
            "education",
            "skills",
            "location",
            "preferred_language",
            "response_style",
            "ai_personality",
            "custom_instructions",
        ]
