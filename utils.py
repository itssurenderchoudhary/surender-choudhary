import re
import os


def clean_text(text):
    """
    Convert text to lowercase and remove special characters.
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def tokenize(text):
    """
    Split text into words.
    """
    return clean_text(text).split()


def highlight_text(text, keywords):
    """
    Highlight searched keywords in preview text.
    """

    highlighted = text

    for keyword in keywords:

        pattern = re.compile(
            re.escape(keyword),
            re.IGNORECASE
        )

        highlighted = pattern.sub(
            lambda m: f"<mark>{m.group(0)}</mark>",
            highlighted
        )

    return highlighted


def read_document(filepath):
    """
    Read text document safely.
    """

    if not os.path.exists(filepath):
        return ""

    try:

        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()

    except Exception:
        return ""


def get_preview(text, length=250):
    """
    Return preview of document.
    """

    if len(text) <= length:
        return text

    return text[:length] + "..."