import re
from typing import List

from backend.schemas import PIIEntity, PIIResponse

# This is a simplified PII redaction. In a real-world scenario, you'd use a dedicated NLP library
# like spaCy, NLTK, or a cloud-based PII detection service.

def redact_pii_simple(text: str) -> PIIResponse:
    redacted_text = text
    entities: List[PIIEntity] = []

    # Simple regex for common PII patterns (email, phone, student ID, names)
    # Email addresses
    emails = list(re.finditer(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', redacted_text))
    for match in emails:
        entities.append(PIIEntity(entity_type="EMAIL", text=match.group(0), start=match.start(), end=match.end()))
        redacted_text = redacted_text.replace(match.group(0), "[EMAIL]")

    # Phone numbers (simple pattern)
    phones = list(re.finditer(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', redacted_text))
    for match in phones:
        entities.append(PIIEntity(entity_type="PHONE_NUMBER", text=match.group(0), start=match.start(), end=match.end()))
        redacted_text = redacted_text.replace(match.group(0), "[PHONE]")

    # Student IDs (example: S12345678, 12345678)
    student_ids = list(re.finditer(r'\b(S\d{8}|\d{8})\b', redacted_text))
    for match in student_ids:
        entities.append(PIIEntity(entity_type="STUDENT_ID", text=match.group(0), start=match.start(), end=match.end()))
        redacted_text = redacted_text.replace(match.group(0), "[STUDENT_ID]")

    # Names (very basic, can be easily improved with NLP)
    # This is highly prone to false positives/negatives without context
    # For demonstration, let's assume common first names followed by a last name
    names = list(re.finditer(r'\b([A-Z][a-z]+(?:\s[A-Z][a-z]+){1,2})\b', redacted_text))
    for match in names:
        # Avoid redacting common words that might be capitalized
        if match.group(0) not in ["The", "And", "Or", "But", "For", "Nor", "On", "At", "To", "From", "By", "With", "About", "Against", "Into", "Through", "Over", "Under", "After", "Before", "Between", "Among", "Along", "Around", "As", "Like", "Through", "Without", "During", "Toward", "Towards", "Upon", "Via", "Within", "Beyond", "Except", "Despite", "Concerning", "Regarding", "Following", "Including", "Minus", "Plus", "Save", "Unlike", "Versus", "Vs", "While", "Whist", "Worth", "Across", "Behind", "Below", "Beside", "Besides", "Close", "Down", "Far", "Inside", "Near", "Next", "Off", "Opposite", "Outside", "Past", "Round", "Since", "Than", "Up", "Upon", "Where", "Within", "Without"]:
            entities.append(PIIEntity(entity_type="PERSON_NAME", text=match.group(0), start=match.start(), end=match.end()))
            redacted_text = redacted_text.replace(match.group(0), "[NAME]")

    return PIIResponse(text=redacted_text, entities=entities)


