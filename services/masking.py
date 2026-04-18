import re


def mask_pii(text: str) -> str:
    """
    Personal information mask karta hai
    before sending to AI — privacy ke liye

    Dashboard aur Home dono pages ke liye use hota hai
    """

    # Indian phone numbers (10 digit — 6-9 se start)
    text = re.sub(
        r'\b[6-9]\d{9}\b',
        '##########',
        text
    )

    # Email addresses
    text = re.sub(
        r'[\w.-]+@[\w.-]+\.\w+',
        '####@####.###',
        text
    )

    # Aadhaar number (12 digit)
    text = re.sub(
        r'\b\d{4}\s?\d{4}\s?\d{4}\b',
        '#### #### ####',
        text
    )

    # PAN card (ABCDE1234F format)
    text = re.sub(
        r'\b[A-Z]{5}\d{4}[A-Z]\b',
        'XXXXX####X',
        text
    )

    # Indian bank account (9-18 digits)
    text = re.sub(
        r'\b\d{9,18}\b',
        '##################',
        text
    )

    # IFSC code
    text = re.sub(
        r'\b[A-Z]{4}0[A-Z0-9]{6}\b',
        'XXXXXXX',
        text
    )

    return text