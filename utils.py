from datetime import datetime


def get_current_time():
    """
    Returns current time.
    """
    return datetime.now().strftime("%I:%M %p")


def get_current_date():
    """
    Returns today's date.
    """
    return datetime.now().strftime("%d-%m-%Y")


def normalize_text(text):
    """
    Converts text to lowercase and removes extra spaces.
    """
    return text.lower().strip()