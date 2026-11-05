
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

from django.contrib.auth import get_user_model

from .models import Conversation, Message, Notification

User = get_user_model()


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@staff_member_required
def admin_dashboard(request):

    context = {
        "total_users": User.objects.count(),

        "active_users": User.objects.filter(
            is_active=True
        ).count(),

        "inactive_users": User.objects.filter(
            is_active=False
        ).count(),

        "total_conversations": Conversation.objects.count(),

        "total_messages": Message.objects.count(),

        "total_notifications": Notification.objects.count(),

        "recent_users": User.objects.order_by(
            "-date_joined"
        )[:5],

        "recent_conversations": Conversation.objects.order_by(
            "-created_at"
        )[:5],
    }

    return render(
        request,
        "chat/admin_dashboard.html",
        context
    )


# ==========================================
# ALL USERS
# ==========================================

@staff_member_required
def admin_users(request):

    users = User.objects.order_by("-date_joined")

    return render(
        request,
        "chat/admin_users.html",
        {"users": users}
    )


# ==========================================
# ACTIVE USERS
# ==========================================

@staff_member_required
def admin_active_users(request):

    users = User.objects.filter(
        is_active=True
    ).order_by("-date_joined")

    return render(
        request,
        "chat/admin_users.html",
        {
            "users": users,
            "page_title": "Active Users"
        }
    )


# ==========================================
# INACTIVE USERS
# ==========================================

@staff_member_required
def admin_inactive_users(request):

    users = User.objects.filter(
        is_active=False
    ).order_by("-date_joined")

    return render(
        request,
        "chat/admin_users.html",
        {
            "users": users,
            "page_title": "Inactive Users"
        }
    )


# ==========================================
# ALL CONVERSATIONS
# ==========================================

@staff_member_required
def admin_conversations(request):

    conversations = Conversation.objects.select_related(
        "user"
    ).order_by("-created_at")

    return render(
        request,
        "chat/admin_conversations.html",
        {"conversations": conversations}
    )


# ==========================================
# ALL MESSAGES
# ==========================================

@staff_member_required
def admin_messages(request):

    messages = Message.objects.select_related(
        "conversation",
        "sender"
    ).order_by("-created_at")

    return render(
        request,
        "chat/admin_messages.html",
        {"messages": messages}
    )


# ==========================================
# ALL NOTIFICATIONS
# ==========================================

@staff_member_required
def admin_notifications(request):

    notifications = Notification.objects.select_related(
        "user"
    ).order_by("-created_at")

    return render(
        request,
        "chat/admin_notifications.html",
        {"notifications": notifications}
    )
