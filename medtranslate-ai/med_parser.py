"""
Medical parser module for text cleaning, term normalization, and medication extraction.
"""

import re

# Mapping of common abbreviations to full generic terms
ABBREVIATION_MAP = {
    "apap": "acetaminophen",
    "asa": "aspirin",
    "hctz": "hydrochlorothiazide",
    "amox": "amoxicillin",
    "met": "metformin",
    "lisin": "lisinopril"
}

# List of known medications in our directory
KNOWN_MEDICATIONS = {
    "amoxicillin", "lisinopril", "metformin", "ibuprofen", "acetaminophen",
    "aspirin", "hydrochlorothiazide", "atorvastatin", "levothyroxine", "albuterol",
    "gabapentin", "amlodipine", "omeprazole", "losartan", "sertraline"
}

# Non-informative terms to ignore when evaluating words as potential medication names
NON_INFORMATIVE_WORDS = {
    "take", "daily", "once", "twice", "thrice", "times", "capsule", "capsules",
    "tablet", "tablets", "mouth", "blood", "pressure", "meal", "meals", "food",
    "water", "morning", "evening", "night", "bedtime", "every", "hours", "needed",
    "pain", "headache", "fever", "wheezing", "cough", "for", "days", "weeks",
    "months", "with", "after", "before", "mg", "mcg", "ml", "g", "puff", "puffs",
    "inhalation", "inhalations", "drop", "drops", "by", "or", "and", "the", "an", "a"
}

# Common pharmaceutical suffixes to help detect unknown/unlisted drug names
DRUG_SUFFIXES = (
    "in", "il", "ol", "pine", "sartan", "pam", "one", "ide", "vir", "mycin", "mab"
)

def parse_medication_data(raw_text: str) -> list[str]:
    """
    Parses medication names from raw prescription text.
    
    Behavior:
    1. Splits text into logical segments by periods, newlines, or bullet points.
    2. Lowercases all text for standardization.
    3. Trims excess whitespace.
    4. Evaluates tokens, normalizes abbreviations, and filters out non-informative words.
    5. Identifies medication names (known list or suffix matches).
    6. Removes duplicates while preserving the order of appearance.
    """
    if not raw_text:
        return []
    
    # 1. Split text into logical segments by periods, newlines, or bullet points
    # Bullet points standard: -, *, •, or numbers followed by dot/parenthesis
    raw_segments = re.split(r'[\n.••*]|\b\d+\s*[-)]\s*', raw_text)
    
    medications = []
    
    for segment in raw_segments:
        # 2. Lowercase and 3. Trim whitespace
        segment = segment.strip().lower()
        if not segment:
            continue
            
        # Tokenize by splitting on word boundaries (non-alphanumeric chars)
        # We clean punctuation from words
        words = re.findall(r'\b[a-z0-9-]+\b', segment)
        
        for word in words:
            # Clean trailing/leading dashes or punctuation
            word = word.strip("-")
            
            # Skip numbers or empty words
            if not word or word.isdigit():
                continue
                
            # 4. Normalize brand/generic terms mapping abbreviations
            normalized = ABBREVIATION_MAP.get(word, word)
            
            # Skip non-informative words
            if normalized in NON_INFORMATIVE_WORDS:
                continue
                
            # 5. Check if it's a known medication or matches a drug suffix
            is_known = normalized in KNOWN_MEDICATIONS
            has_suffix = normalized.endswith(DRUG_SUFFIXES) and len(normalized) > 3
            
            if is_known or has_suffix:
                if normalized not in medications:
                    medications.append(normalized)
                    
    # Fallback: if no medications parsed, but there's alphanumeric text,
    # let's try a scan of the entire raw text for known medications directly.
    lower_raw = raw_text.lower()
    for known in KNOWN_MEDICATIONS:
        if known in lower_raw and known not in medications:
            # Find the position to insert maintaining appearance order
            pos = lower_raw.find(known)
            medications.append((pos, known))
            
    # If we used fallback, sort by the position and convert to list of strings
    if medications and isinstance(medications[0], tuple):
        medications.sort(key=lambda x: x[0])
        medications = [med for _, med in medications]
        
    # Also scan for abbreviation mappings in the raw text directly as fallback
    for abbr, full_name in ABBREVIATION_MAP.items():
        if re.search(r'\b' + re.escape(abbr) + r'\b', lower_raw) and full_name not in medications:
            medications.append(full_name)
            
    # Ensure all list items are strings and unique (preserves order)
    seen = set()
    unique_meds = []
    for med in medications:
        if med not in seen:
            seen.add(med)
            unique_meds.append(med)
            
    return unique_meds
