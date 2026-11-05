from django.urls import path
from .views import documents_api
from . import views
from .admin_views import (
    admin_dashboard,
    admin_users,
    admin_active_users,
    admin_inactive_users,
    admin_conversations,
    admin_messages,
    admin_notifications,
)
from .views import AnalyticsView, NotificationListView, NotificationMarkReadView,  NotificationUnreadCountView



urlpatterns = [

    path("chat/", views.chat_page, name="chat_page"),
    
    path("conversations/",views.conversation_list_create,name="conversation-list-create"),
    path("conversations/<int:conversation_id>/messages/",views.conversation_messages,name="conversation-messages"),
    path("conversations/<int:conversation_id>/messages/send/",views.send_message,name="send-message"),
    path("conversations/<int:conversation_id>/delete/",views.delete_conversation,name="delete-conversation"
    ),

    path(
        "memories/",
        views.memories,
        name="memories"
        ),


    path(
    "memories/<int:memory_id>/update/",
    views.update_memory,
    name="update_memory"
),


    path(
        "memories/<int:memory_id>/delete/",
        views.delete_memory,
        name="delete_memory"
        ),

    path(
    "memories-page/",
    views.memories_page,
    name="memories_page"
),

path("documents/", views.documents_page, name="documents_page"),
path("documents/list/", views.documents_api, name="documents_api"),
path(
    "documents/<int:document_id>/ask/",
    views.document_question_api,
    name="document_question_api",
),

path(
    "images/",
    views.images_page,
    name="images_page"
),

path(
    "images/list/",
    views.images_api,
    name="images_api"
),

path(
    "images/<int:image_id>/ask/",
    views.image_question_api,
    name="image_question_api"
),

path(
    "analytics/",
    AnalyticsView.as_view(),
    name="analytics"
),

path(
    "notifications/",
    NotificationListView.as_view(),
    name="notifications"
),

path(
    "notifications/<int:notification_id>/read/",
    NotificationMarkReadView.as_view(),
    name="notification-mark-read"
),

path(
    "notifications/unread-count/",
    NotificationUnreadCountView.as_view(),
    name="notification-unread-count"
),

path("admin-dashboard/", admin_dashboard, name="admin-dashboard"),


# ==========================================
# ADMIN MANAGEMENT URLS
# ==========================================

path(
    "admin-users/",
    admin_users,
    name="admin_users"
),

path(
    "admin-active-users/",
    admin_active_users,
    name="admin_active_users"
),

path(
    "admin-inactive-users/",
    admin_inactive_users,
    name="admin_inactive_users"
),

path(
    "admin-conversations/",
    admin_conversations,
    name="admin_conversations"
),

path(
    "admin-messages/",
    admin_messages,
    name="admin_messages"
),

path(
    "admin-notifications/",
    admin_notifications,
    name="admin_notifications"
),


 path(
        "ai-tools/",
        views.ai_tools_view,
        name="ai_tools"
    ),

    # AI Tools API — keep this BEFORE the dynamic tool page
    path(
        "ai-tools/generate/",
        views.AIToolView.as_view(),
        name="ai_tools_api"
    ),

    # Individual tool pages
    path(
        "ai-tools/<str:tool_name>/",
        views.ai_tool_page,
        name="ai_tool_page"
    ),

]

