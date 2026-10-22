from django.conf import settings
from openai import OpenAI
from .models import Memory
from accounts.models import Profile
import json


def get_user_personalization(user):

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    # Response style
    if profile.response_style == "Simple":
        style_instruction = (
            "Use simple, beginner-friendly language."
        )

    elif profile.response_style == "Detailed":
        style_instruction = (
            "Give detailed explanations with useful examples."
        )

    elif profile.response_style == "Concise":
        style_instruction = (
            "Keep the response short, direct and to the point."
        )

    elif profile.response_style == "Step-by-step":
        style_instruction = (
            "Explain the answer step by step."
        )

    elif profile.response_style == "Professional":
        style_instruction = (
            "Use professional and technically precise language."
        )

    else:
        style_instruction = (
            "Give clear and helpful explanations."
        )


    # AI personality
    if profile.ai_personality == "Teacher":
        personality_instruction = (
            "Act like a patient teacher. "
            "Explain concepts clearly and use examples."
        )

    elif profile.ai_personality == "Mentor":
        personality_instruction = (
            "Act like a supportive mentor. "
            "Guide the user and suggest practical next steps."
        )

    elif profile.ai_personality == "Professional":
        personality_instruction = (
            "Use a professional communication style."
        )

    elif profile.ai_personality == "Casual":
        personality_instruction = (
            "Use a casual and conversational communication style."
        )

    else:
        personality_instruction = (
            "Be friendly, helpful and encouraging."
        )


    personalization = f"""
USER PROFILE:

Education:
{profile.education}

Skills:
{profile.skills}


USER PREFERENCES:

Preferred Language:
{profile.preferred_language}

Response Style:
{profile.response_style}

AI Personality:
{profile.ai_personality}


RESPONSE INSTRUCTIONS:

{style_instruction}

{personality_instruction}


CUSTOM USER INSTRUCTIONS:

{profile.custom_instructions}
"""

    return personalization

def generate_ai_response(messages, memories=None, user=None):

    # --------------------------------
    # Create memory text
    # --------------------------------

    memory_text = ""

    if memories:
        memory_text = "\n".join(
            f"- {memory}"
            for memory in memories
        )

    # --------------------------------
    # Get user personalization
    # --------------------------------

    personalization = ""

    if user:
        personalization = get_user_personalization(user)

    # --------------------------------
    # TEST C - Personalization Debug
    # --------------------------------

    print("========== PERSONALIZATION ==========")
    print(personalization)
    print("=====================================")

    # --------------------------------
    # Create OpenAI client
    # --------------------------------

    client = OpenAI(
        api_key=settings.OPENAI_API_KEY
    )

    # --------------------------------
    # AI personality and instructions
    # --------------------------------

    personality = """
You are a helpful personal AI assistant.

Your name is AI Clone.

Follow these rules:

- Give clear and helpful answers.
- Explain difficult topics according to the user's preferred response style.
- For programming questions, provide practical examples.
- Respect the user's preferred language.
- Follow the user's selected AI personality.
- Keep answers relevant to the user's question.
- If the user asks a technical question, explain it step by step when useful.
- Use the conversation history to understand the user's context.
- Use the user's saved memories when they are relevant.
- Do not mention saved memories unless it is natural or the user asks about them.
- Never invent personal information about the user.
"""

    # --------------------------------
    # Add personalization to AI instructions
    # --------------------------------

    if personalization:
        personality += f"""

USER PERSONALIZATION:

{personalization}

Use these preferences when generating your response.
"""

    # --------------------------------
    # Create memory context
    # --------------------------------

    memory_context = ""

    if memory_text:
        memory_context = f"""
Important information about the user:

{memory_text}

Use this information only when relevant.
"""

    # --------------------------------
    # Create final input for AI
    # --------------------------------

    input_messages = []

    if memory_context:
        input_messages.append({
            "role": "user",
            "content": memory_context
        })

    # Debug information
    print("DEBUG messages type:", type(messages))
    print("DEBUG memories type:", type(memories))
    print("DEBUG user type:", type(user))
    print("DEBUG input_messages type:", type(input_messages))

    input_messages.extend(messages)

    # --------------------------------
    # Generate AI response
    # --------------------------------

    response = client.responses.create(
        model="gpt-6-luna",
        instructions=personality,
        input=input_messages
    )

    return response.output_text

def detect_memory(message):

    client = OpenAI(
        api_key=settings.OPENAI_API_KEY
    )

    prompt = f"""
Analyze the user's message and determine whether it contains
useful long-term information that should potentially be remembered.

Useful memories can include:

- Personal information
- Education
- Preferences
- Technical skills
- Goals
- Other long-term information

Do NOT consider temporary questions, casual conversation,
or information that is only relevant to the current message
as a memory.

User message:

{message}

Return ONLY valid JSON.

If the message contains useful memory, return:

{{
    "should_save": true,
    "category": "personal",
    "content": "short memory statement"
}}

The category must be one of:

personal
education
preference
technical
goal
other

If there is no useful memory, return:

{{
    "should_save": false
}}
"""

    response = client.responses.create(
        model="gpt-6-luna",
        input=prompt
    )

    return response.output_text


def get_relevant_memories(user, query):

    memories = Memory.objects.filter(
        user=user
    ).order_by("-updated_at")

    if not memories.exists():
        return []

    memory_text = "\n".join(
        f"{memory.id}. [{memory.category}] {memory.content}"
        for memory in memories
    )

    client = OpenAI(
        api_key=settings.OPENAI_API_KEY
    )

    prompt = f"""
You are selecting relevant memories for an AI assistant.

User query:

{query}

Available memories:

{memory_text}

Select only the memory IDs that are useful for answering
the user's query.

Return ONLY valid JSON:

{{
    "memory_ids": [1, 3]
}}

If no memories are relevant:

{{
    "memory_ids": []
}}
"""

    response = client.responses.create(
        model="gpt-6-luna",
        input=prompt
    )

    try:

        result = json.loads(
            response.output_text
        )

        memory_ids = result.get(
            "memory_ids",
            []
        )

        relevant_memories = Memory.objects.filter(
            user=user,
            id__in=memory_ids
        ).order_by("-updated_at")

        return [
            memory.content
            for memory in relevant_memories
        ]

    except Exception as e:

        print(
            "MEMORY SELECTION ERROR:",
            str(e)
        )

        return []