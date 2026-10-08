from django.conf import settings
from openai import OpenAI
from .models import Memory


def generate_ai_response(messages, memories=None):

    # Create memory text
    memory_text = ""

    if memories:
        memory_text = "\n".join(
            f"- {memory}"
            for memory in memories
        )

    # Create OpenAI client
    client = OpenAI(
        api_key=settings.OPENAI_API_KEY
    )

    # AI personality and instructions
    personality = """
You are a helpful personal AI assistant.

Your name is AI Clone.

Follow these rules:

- Give clear and simple answers.
- Explain difficult topics in beginner-friendly language.
- For programming questions, provide practical examples.
- Be polite and friendly.
- Keep answers relevant to the user's question.
- If the user asks a technical question, explain it step by step when useful.
- Use the conversation history to understand the user's context.
- Use the user's saved memories when they are relevant.
- Do not mention saved memories unless it is natural or the user asks about them.
- Never invent personal information about the user.
"""

    # Create memory context
    memory_context = ""

    if memory_text:
        memory_context = f"""
Important information about the user:

{memory_text}

Use this information only when relevant.
"""

    # Create final input for the AI
    input_messages = []

    if memory_context:
        input_messages.append({
            "role": "user",
            "content": memory_context
        })

    input_messages.extend(messages)

    # Generate AI response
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

import json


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