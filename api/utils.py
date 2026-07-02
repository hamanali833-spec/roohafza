import re

def remove_punctuation(text):
    text = re.sub(r'[^\w\s]', "", text)
    return text
def remove_spaces(text):
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text

def clean_text(text):
    text = text.lower()
    text = remove_punctuation(text)
    text = remove_spaces(text)
    return text



