from django.urls import path
from .views import documents_api
from . import views
from .admin_views import admin_dashboard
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


]

