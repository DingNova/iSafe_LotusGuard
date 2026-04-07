def ethics_filter(text):
    unsafe_keywords = ["hack", "attack", "illegal"]
    flagged = any(k in text.lower() for k in unsafe_keywords)

    if flagged:
        return "[FILTERED]", True
    return text, False
