from .models import Notification


def create_notification(user, title, message, notification_type="general"):
    """
    Create a notification for the given user.
    """

    if user is None or not user.is_authenticated:
        return None

    notification = Notification.objects.create(
        user=user,
        title=title,
        message=message,
        notification_type=notification_type,
    )

    return notification