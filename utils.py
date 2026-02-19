import re


def clean_text(text):
    """
    Cleans extracted text by removing extra spaces and line breaks.
    """
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()
