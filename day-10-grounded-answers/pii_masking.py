import re


def mask_pii(text: str) -> str:
    """Mask common email addresses and Indian phone numbers."""

    # Mask email addresses
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "<EMAIL>",
        text
    )

    # Mask Indian phone numbers (10 digits, optionally with +91)
    text = re.sub(
        r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
        "<PHONE>",
        text
    )

    return text


if __name__ == "__main__":
    sample = (
        "My name is Rahul Sharma. "
        "My email is rahul@example.com. "
        "My phone number is 9876543210."
    )

    print("Original:", sample)
    print("Masked:", mask_pii(sample))