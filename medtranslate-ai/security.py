"""
Security module containing validation, sanitization, and PII masking logic.
"""

import re

def sanitize_text(text: str) -> str:
    """
    Removes potential script tags, masks sensitive PII (emails, phone numbers, SSNs),
    and trims whitespace.
    """
    if not text:
        return ""
    
    # Trim leading/trailing whitespace
    text = text.strip()
    
    # Remove HTML <script> tags and their contents
    text = re.sub(r'<script.*?>.*?</script>', '', text, flags=re.IGNORECASE | re.DOTALL)
    # Remove simple HTML tags to prevent render injections
    text = re.sub(r'<[^>]*>', '', text)
    
    # Mask Email Addresses
    # e.g., patient@example.com -> [EMAIL MASKED]
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    text = re.sub(email_pattern, '[EMAIL MASKED]', text)
    
    # Mask US SSN pattern: 3 digits - 2 digits - 4 digits
    ssn_pattern = r'\b\d{3}-\d{2}-\d{4}\b'
    text = re.sub(ssn_pattern, '[SSN MASKED]', text)
    
    # Mask Phone Numbers (standard formats like 123-456-7890, 555-0199, +1 123 456 7890, etc.)
    phone_pattern = r'\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b|\b\d{3}[-.\s]?\d{4}\b'
    text = re.sub(phone_pattern, '[PHONE MASKED]', text)
    
    return text

def validate_prescription_input(text: str) -> tuple[bool, str]:
    """
    Validates the prescription text:
    - Checks that it's not empty and meets minimum character requirement (>= 5 chars).
    - Checks that the length does not exceed safety limits (<= 5000 chars) to prevent injection.
    - Checks that it contains recognizable alphanumeric text.
    
    Returns:
        tuple[bool, str]: (True, "") if valid, else (False, "error message")
    """
    if not text:
        return False, "Input cannot be empty."
    
    cleaned = text.strip()
    if len(cleaned) < 5:
        return False, "Prescription text is too short. Please provide a more complete input (minimum 5 characters)."
        
    if len(cleaned) > 5000:
        return False, "Prescription text exceeds the maximum allowed length of 5000 characters."
    
    # Check if there is at least one alphanumeric character
    if not any(char.isalnum() for char in cleaned):
        return False, "Prescription text must contain recognizable text (letters or numbers)."
        
    return True, ""
