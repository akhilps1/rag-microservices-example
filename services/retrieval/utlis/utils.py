from datetime import datetime

import hashlib

def doc_hash(text: str) -> str:
    """Hash a text document for embedding caching."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4,
    "may": 5, "jun": 6, "jul": 7, "aug": 8,
    "sep": 9, "oct": 10, "nov": 11, "dec": 12
}

def compute_next_intake_month(intake_list, intake_type, today=None):
    """Compute the next intake month dynamically."""
    if today is None:
        today = datetime.now().month

    if intake_type.lower() in {"rolling", "monthly"}:
        return today

    if not intake_list:
        return None

    months = sorted(MONTHS[m.lower()] for m in intake_list if m.lower() in MONTHS)
    if not months:
        return None

    for m in months:
        if m >= today:
            return m
    return months[0]

