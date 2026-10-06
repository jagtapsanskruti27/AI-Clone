from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.auth.decorators import login_required

# Create your views here.
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer
from .services import generate_ai_response


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def conversation_list_create(request):

    if request.method == "GET":
        print("API USER:", request.user, flush=True)
        print("USER ID:", request.user.id, flush=True)
        print("AUTHENTICATED:", request.user.is_authenticated, flush=True)

        conversations = Conversation.objects.filter(
            user=request.user
        ).order_by("-updated_at")

        print("CONVERSATION COUNT:", conversations.count(), flush=True)

        serializer = ConversationSerializer(
            conversations,
            many=True
        )

        return Response(serializer.data)

    if request.method == "POST":
        title = request.data.get(
            "title",
            "New Conversation"
        )

        conversation = Conversation.objects.create(
            user=request.user,
            title=title
        )

        serializer = ConversationSerializer(conversation)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def conversation_messages(request, conversation_id):

    try:
        conversation = Conversation.objects.get(
            id=conversation_id,
            user=request.user
        )
    except Conversation.DoesNotExist:
        return Response(
            {"error": "Conversation not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    messages = Message.objects.filter(
        conversation=conversation
    ).order_by("created_at")

    serializer = MessageSerializer(
        messages,
        many=True
    )

    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def send_message(request, conversation_id):

    # Find the conversation belonging to the logged-in user
    try:
        conversation = Conversation.objects.get(
            id=conversation_id,
            user=request.user
        )
    except Conversation.DoesNotExist:
        return Response(
            {"error": "Conversation not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    # Get message from request
    content = request.data.get("content", "").strip()

    # Check for empty message
    if not content:
        return Response(
            {"error": "Message cannot be empty."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Save user's message
    user_message = Message.objects.create(
        conversation=conversation,
        sender=request.user,
        message_type="user",
        content=content
    )

    # Get all messages from this conversation
    conversation_messages = Message.objects.filter(
        conversation=conversation
    ).order_by("created_at")

    # Convert database messages into AI conversation format
    messages = []

    for message in conversation_messages:
        role = (
            "user"
            if message.message_type == "user"
            else "assistant"
        )

        messages.append({
            "role": role,
            "content": message.content
        })

    # Generate AI response
    try:
        ai_response = generate_ai_response(messages)

    except Exception as e:
        print("AI ERROR:", str(e))
        return Response(
            {
                 "error": "AI service is currently unavailable. Please try again."
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

    # Save AI response
    assistant_message = Message.objects.create(
        conversation=conversation,
        sender=None,
        message_type="assistant",
        content=ai_response
    )

    # Return AI response to frontend
    return Response(
        MessageSerializer(assistant_message).data,
        status=status.HTTP_201_CREATED
    )

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_conversation(request, conversation_id):

    try:
        conversation = Conversation.objects.get(
            id=conversation_id,
            user=request.user
        )
    except Conversation.DoesNotExist:
        return Response(
            {"error": "Conversation not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    conversation.delete()

    return Response(
        {"message": "Conversation deleted successfully."},
        status=status.HTTP_200_OK
    )

@login_required
@ensure_csrf_cookie
def chat_page(request):
    return render(request, "chat/chat.html")