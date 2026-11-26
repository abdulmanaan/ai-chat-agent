import os
from groq import Groq

# Initialize the Groq client using API key from environment
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

DAILY_MESSAGE_LIMIT = 100


def get_ai_response(conversation_history):
    """
    Send conversation history to Groq API and get AI response.
    """
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=conversation_history,
        max_tokens=1000,
        temperature=0.7,
    )
    return response.choices[0].message.content


def get_messages_left(user, today):
    """
    Return how many messages the user has left today.
    """
    from .models import DailyMessageCount
    try:
        record = DailyMessageCount.objects.get(user=user, date=today)
        used = record.count
    except DailyMessageCount.DoesNotExist:
        used = 0

    return max(0, DAILY_MESSAGE_LIMIT - used)


def increment_message_count(user, today):
    """
    Add 1 to the user's message count for today.
    Creates the record if it doesn't exist yet.
    """
    from .models import DailyMessageCount
    record, created = DailyMessageCount.objects.get_or_create(
        user=user,
        date=today,
        defaults={'count': 0}
    )
    record.count += 1
    record.save()
    return record.count
