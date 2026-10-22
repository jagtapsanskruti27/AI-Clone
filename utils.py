def get_user_personalization(user):

    profile = user.profile

    return f"""
User Information:
Education: {profile.education}
Skills: {profile.skills}
Location: {profile.location}

User Preferences:
Language: {profile.preferred_language}
Response Style: {profile.response_style}
AI Personality: {profile.ai_personality}

Custom Instructions:
{profile.custom_instructions}
"""