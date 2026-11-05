from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required 
from django.shortcuts import redirect, render

from chat.models import Conversation, Message, Memory, Document

from .forms import RegisterForm, ProfileForm
from chat.notifications import create_notification

@login_required
def dashboard_view(request):

    user = request.user

    # User Dashboard Statistics
    total_conversations = Conversation.objects.filter(
        user=user
    ).count()

    total_messages = Message.objects.filter(
        conversation__user=user
    ).count()

    total_memories = Memory.objects.filter(
        user=user
    ).count()

    total_documents = Document.objects.filter(
        user=user
    ).count()

    context = {
        "total_conversations": total_conversations,
        "total_messages": total_messages,
        "total_memories": total_memories,
        "total_documents": total_documents,
    }

    return render(
        request,
        "dashboard.html",
        context
    )


def register_view(request):
    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request,
                "Account created successfully."
            )

            return redirect("profile")
    else:
        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )

def login_view(request):
    if request.user.is_authenticated:
            return redirect("dashboard")

    if request.method == "POST":
         from django.contrib.auth import authenticate

         username = request.POST.get("username")
         password = request.POST.get("password")

         user = authenticate(
              request,
              username = username,
              password = password
         )

         if user is not None:
            login(request, user)

            messages.success(
                request,
                "Login successful."
            )

            return redirect("dashboard")

            messages.error(
            request,
            "Invalid username or password."
        )

    return render(request, "accounts/login.html")


@login_required
def profile_view(request):
    profile = request.user.profile

    if request.method == "POST":
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            # Save the profile
            form.save()

            # Create notification after profile is saved
            create_notification(
                user=request.user,
                title="Profile updated",
                message="Your profile information has been updated successfully.",
                notification_type="profile",
            )

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect("profile")

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        "accounts/profile.html",
        {
            "form": form,
            "user": request.user,
        }
    )

@login_required
def logout_view(request):
    logout(request)

    messages.success(
        request,
        "You have been logged out."
    )

    return redirect("login")


