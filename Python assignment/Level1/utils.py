import re

def clean_text(s: str) -> str:
    """Trim, lowercase, and remove characters other than letters, digits and spaces."""
    text = s.strip().lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return re.sub(r"\s+", " ", text)
