
def generate_tool_prompt(
    tool_name,
    user_input,
    options=None
):
    """
    Generate instructions for a specific AI tool.
    """

    options = options or {}

    # AI Content Generator
    if tool_name == "content":

        content_type = options.get(
            "content_type", "general content"
        )

        tone = options.get(
            "tone", "professional"
        )

        return f"""
You are an AI content writing assistant.

Generate {content_type} based on the user's topic.

Use a {tone} tone.

Topic:
{user_input}

Write useful, original, well-structured content.
"""


    # AI Summarizer
    elif tool_name == "summarizer":

        summary_length = options.get(
            "summary_length", "medium"
        )

        return f"""
You are an AI summarization assistant.

Summarize the following text.

Summary length: {summary_length}

Make the summary clear and easy to understand.
Preserve the important information.

Text:
{user_input}
"""


    # AI Translator
    elif tool_name == "translator":

        source_language = options.get(
            "source_language", "English"
        )

        target_language = options.get(
            "target_language", "Marathi"
        )

        return f"""
You are an AI translation assistant.

Translate the following text.

Source language: {source_language}
Target language: {target_language}

Preserve the original meaning and context.
Do not add unnecessary explanations.

Text:
{user_input}
"""


    # AI Grammar Checker
    elif tool_name == "grammar":

        return f"""
You are an AI grammar correction assistant.

Correct the grammar, spelling, and punctuation
of the following text.

Keep the original meaning unchanged.

Return:
1. Corrected text
2. Brief explanation of important corrections

Text:
{user_input}
"""


    # AI Code Assistant
    elif tool_name == "code":

        programming_language = options.get(
            "programming_language", "Python"
        )

        code_action = options.get(
            "code_action", "generate"
        )

        return f"""
You are an AI programming assistant.

Programming language: {programming_language}

Task: {code_action}

User request:
{user_input}

Provide correct, readable code.
Explain the solution clearly.
Use beginner-friendly explanations when appropriate.
"""


    # AI Question Generator
    elif tool_name == "questions":

        question_type = options.get(
            "question_type", "MCQ"
        )

        number_of_questions = options.get(
            "number_of_questions", 5
        )

        return f"""
You are an educational question-generation assistant.

Generate {number_of_questions} questions.

Question type: {question_type}

Topic or source text:
{user_input}

For MCQs:
- Provide four options.
- Clearly identify the correct answer.
- Provide a short explanation.

For descriptive questions:
- Include appropriate answers when requested.

Ensure questions are relevant and accurate.
"""


    return None
