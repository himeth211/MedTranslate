"""
Communicator module for formatting and styling clinical outputs for the UI.
"""

def format_interpretation(interpretation: dict) -> dict:
    """
    Formats the clinical interpretation dict for final UI rendering.
    
    Extracts the medication name and explanation only; dosage instructions,
    safety badges, and warnings headings have been removed per scope requirements.
    """
    title = interpretation.get("title", "Medication Summary")
    
    # Extract medication name from title (e.g., "Medication Overview for Amoxicillin" -> "Amoxicillin")
    medication_name = "Unknown Medication"
    if "for " in title:
        medication_name = title.split("for ", 1)[1]
        
    display_heading = f"💊 Identified Medications: {medication_name}"
    
    # Only keep the plain-language explanation of what the medication is
    explanation = interpretation.get("simple_explanation", "")
    
    # Warnings are kept as-is (without the 'Critical Safety Warnings:' prefix)
    warnings = interpretation.get("warnings", "")
    
    # Professional reminder note
    professional_note = (
        "📋 **Professional Reminder**:\n"
        "Always verify medications and potential interactions "
        "with your doctor or pharmacist."
    )
    
    return {
        "display_heading": display_heading,
        "medication_name": medication_name,
        "explanation": explanation,
        "warnings": warnings,
        "professional_note": professional_note,
    }
