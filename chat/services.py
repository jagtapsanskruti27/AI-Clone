from django.conf import settings
from openai import OpenAI


def generate_ai_response(messages):

    client = OpenAI(
        api_key=settings.OPENAI_API_KEY
    )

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
"""

    response = client.responses.create(
        model="gpt-6-luna",
        instructions=personality,
        input=messages
    )

    return response.output_text