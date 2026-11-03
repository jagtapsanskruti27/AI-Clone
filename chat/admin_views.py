from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.contrib.auth import get_user_model

from .models import Conversation, Message, Notification

User = get_user_model()


@staff_member_required
def admin_dashboard(request):
    context = {
        "total_users": User.objects.count(),
        "active_users": User.objects.filter(is_active=True).count(),
        "inactive_users": User.objects.filter(is_active=False).count(),
        "total_conversations": Conversation.objects.count(),
        "total_messages": Message.objects.count(),
        "total_notifications": Notification.objects.count(),
        "recent_users": User.objects.order_by("-date_joined")[:5],
        "recent_conversations": Conversation.objects.order_by("-created_at")[:5],
    }

    return render(request, "chat/admin_dashboard.html", context)