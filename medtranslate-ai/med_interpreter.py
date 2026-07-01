"""
Medical interpreter module containing simulated LLM clinical explanation synthesis.
"""

# Hardcoded expert system database of common medications (simulating offline clinical knowledge base)
DRUG_KNOWLEDGE_BASE = {
    "amoxicillin": {
        "category": "Antibiotic",
        "explanation": "Amoxicillin is an antibiotic medication used to treat bacterial infections. It works by stopping the growth of bacteria. It will not work for viral infections such as colds or the flu.",
        "instructions": [
            "Take this medication by mouth exactly as directed by your doctor.",
            "Space your doses evenly throughout the day.",
            "Complete the entire course of this antibiotic even if you feel better. Stopping early may allow bacteria to continue growing and lead to a return of the infection.",
            "If you miss a dose, take it as soon as you remember, unless it is close to your next scheduled dose."
        ],
        "warnings": "May cause diarrhea, nausea, stomach upset, or skin rash. Seek immediate emergency medical care if you experience symptoms of a severe allergic reaction (such as hives, swelling of the face/throat, or difficulty breathing)."
    },
    "lisinopril": {
        "category": "Maintenance",
        "explanation": "Lisinopril is a blood pressure medication (an ACE inhibitor). It works by relaxing and widening your blood vessels, which lowers your blood pressure and makes it easier for your heart to pump blood.",
        "instructions": [
            "Take this medication by mouth once daily, with or without food.",
            "Take it at the same time every day to maintain consistent blood levels.",
            "Do not stop taking this medication suddenly, even if you feel fine, as high blood pressure usually has no symptoms.",
            "Check your blood pressure regularly as directed by your healthcare provider."
        ],
        "warnings": "May cause a persistent dry cough, lightheadedness, or dizziness. Avoid potassium supplements or salt substitutes containing potassium without consulting your doctor first."
    },
    "metformin": {
        "category": "Maintenance",
        "explanation": "Metformin is an oral medication used to manage blood sugar levels in patients with type 2 diabetes. It helps your body respond better to the insulin it produces and reduces the amount of sugar made by your liver.",
        "instructions": [
            "Take this medication with meals to reduce the chance of stomach upset.",
            "Take it consistently at the same times every day as prescribed.",
            "Monitor your blood sugar levels regularly as directed by your doctor.",
            "Stay well-hydrated while taking this medication."
        ],
        "warnings": "Common side effects include mild nausea, stomach upset, or gas. Contact your doctor immediately if you experience severe fatigue, muscle pain, or difficulty breathing, which could be symptoms of a rare but serious condition called lactic acidosis."
    },
    "ibuprofen": {
        "category": "Pain Reliever",
        "explanation": "Ibuprofen is a nonsteroidal anti-inflammatory drug (NSAID) used to relieve pain, reduce swelling, and lower fever.",
        "instructions": [
            "Take this medication by mouth, usually every 4 to 6 hours as needed for pain, or as directed by your doctor.",
            "Always take ibuprofen with food, milk, or an antacid to prevent stomach irritation.",
            "Use the lowest effective dose for the shortest duration necessary to manage your symptoms.",
            "Do not exceed the maximum daily limit (typically 1200mg to 3200mg for adults, depending on medical direction)."
        ],
        "warnings": "May cause stomach upset, heartburn, or nausea. Do not take with other NSAIDs (such as aspirin or naproxen) and avoid alcohol to reduce the risk of stomach bleeding."
    },
    "acetaminophen": {
        "category": "Pain Reliever",
        "explanation": "Acetaminophen (also known as paracetamol or APAP) is a common pain reliever and fever reducer used to treat mild to moderate pain.",
        "instructions": [
            "Take this medication by mouth, typically every 4 to 6 hours as needed for pain or fever.",
            "Do not exceed the maximum daily limit (usually 3,000mg to 4,000mg per day for adults) to prevent severe liver damage.",
            "Check other over-the-counter medications carefully to ensure they do not also contain acetaminophen.",
            "Avoid alcohol while taking this medication as it increases the risk of liver damage."
        ],
        "warnings": "Taking too much acetaminophen can cause severe, life-threatening liver damage. Stop use and consult a doctor if pain lasts more than 10 days or fever lasts more than 3 days."
    },
    "aspirin": {
        "category": "Pain Reliever",
        "explanation": "Aspirin is a medication used to reduce fever, relieve mild to moderate pain, and lower inflammation. It can also act as a blood thinner to prevent heart attacks.",
        "instructions": [
            "Take this medication by mouth with a full glass of water, unless directed otherwise.",
            "Take with food or milk if stomach upset occurs.",
            "Do not crush or chew enteric-coated tablets; swallow them whole.",
            "Use exactly as prescribed or directed by the packaging instructions."
        ],
        "warnings": "May cause stomach bleeding, ringing in the ears, or nausea. Do not give aspirin to children or teenagers recovering from chickenpox or flu-like symptoms due to the risk of Reye's syndrome."
    },
    "hydrochlorothiazide": {
        "category": "Maintenance",
        "explanation": "Hydrochlorothiazide is a water pill (diuretic) used to treat high blood pressure and fluid retention (edema). It helps your body get rid of extra salt and water by increasing urination.",
        "instructions": [
            "Take this medication by mouth once daily, typically in the morning to prevent waking up at night to urinate.",
            "Take it consistently every day, even if you feel well.",
            "Drink plenty of fluids as directed, but follow your doctor's specific liquid intake guidelines.",
            "Limit your exposure to direct sunlight, as this drug can make your skin more sensitive to sunburn."
        ],
        "warnings": "May cause dizziness, dehydration, muscle cramps, or an increase in thirst. Monitor your blood pressure and kidney function regularly."
    },
    "atorvastatin": {
        "category": "Maintenance",
        "explanation": "Atorvastatin is a statin medication used to lower bad cholesterol and fats (like LDL and triglycerides) and raise good cholesterol (HDL) in the blood. It helps reduce the risk of heart attack and stroke.",
        "instructions": [
            "Take this medication by mouth once daily, with or without food, at the same time each day.",
            "Maintain a cholesterol-lowering diet and exercise plan as recommended by your doctor.",
            "Avoid consuming large quantities of grapefruit or grapefruit juice, as it can increase the drug's levels in your blood.",
            "Take it consistently to achieve long-term cholesterol management."
        ],
        "warnings": "May cause mild joint pain, diarrhea, or muscle aches. Contact your doctor immediately if you experience unexplained muscle pain, tenderness, or muscle weakness, especially if accompanied by fever."
    },
    "levothyroxine": {
        "category": "Maintenance",
        "explanation": "Levothyroxine is a hormone replacement therapy used to treat an underactive thyroid (hypothyroidism). It replaces the thyroid hormone that your body is not producing enough of.",
        "instructions": [
            "Take this medication by mouth on an empty stomach, 30 to 60 minutes before breakfast.",
            "Take it with a full glass of water to prevent the tablet from dissolving in your throat.",
            "Avoid taking calcium supplements, iron supplements, or antacids within 4 hours of this medication, as they reduce absorption.",
            "Take this medication daily at the same time to keep thyroid hormone levels steady."
        ],
        "warnings": "Side effects are rare when the dosage is correct. Contact your doctor if you experience symptoms of too much thyroid hormone, such as a rapid heart rate, sweating, nervousness, or heat intolerance."
    },
    "albuterol": {
        "category": "General",
        "explanation": "Albuterol is a bronchodilator (quick-relief inhaler) that relaxes the muscles in your airways to open them up, making it easier to breathe. It is used to prevent and treat wheezing and shortness of breath caused by asthma or other lung conditions.",
        "instructions": [
            "Inhale this medication by mouth as directed by your doctor, usually every 4 to 6 hours as needed for sudden breathing difficulty.",
            "Shake the inhaler container well before each spray.",
            "If using two puffs, wait at least 1 minute between inhalations.",
            "Always keep your rescue inhaler with you and monitor the dose counter to ensure it is not empty."
        ],
        "warnings": "May cause shakiness, rapid heartbeat, throat irritation, or nervousness. If your breathing worsens immediately after using this inhaler, seek emergency medical help right away."
    }
}

def interpret_prescription(medications: list[str]) -> dict:
    """
    Simulates clinical interpretation logic based on identified medications.
    
    Returns a dictionary with:
    - title: "Medication Overview for [Names]"
    - simple_explanation: Clear summary of what the medication is and what it does.
    - instructions: Patient-friendly, plain language dosage/frequency instructions (3-4 bullet points).
    - warnings: Core safety alerts, side effects, and drug-drug interactions.
    - professional_reminder: Warning to consult medical practitioners.
    - safety_status: "Verified" if all medications are known, "Caution Required" if any are unknown or missing.
    """
    if not medications:
        return {
            "title": "Medication Overview - Undetected",
            "simple_explanation": "No specific active ingredients or medication names were recognized in the prescription text.",
            "instructions": [
                "Please review the uploaded prescription text or file for accuracy.",
                "Ensure that the medication names are spelled correctly.",
                "Consult your doctor or pharmacist if the label is unreadable or unclear."
            ],
            "warnings": "Without identifying the active ingredient, we cannot provide drug-specific warnings or instructions.",
            "professional_reminder": "Always verify prescription instructions directly with your doctor or pharmacist.",
            "safety_status": "Caution Required"
        }
        
    all_verified = True
    names_cap = []
    explanations = []
    instructions_list = []
    warnings_list = []
    
    for med in medications:
        med_key = med.lower().strip()
        names_cap.append(med.capitalize())
        
        if med_key in DRUG_KNOWLEDGE_BASE:
            data = DRUG_KNOWLEDGE_BASE[med_key]
            category = data["category"]
            
            explanations.append(f"**{med.capitalize()} ({category})**:\n{data['explanation']}")
            
            # Format custom instructions block
            category_emphasis = ""
            if category == "Antibiotic":
                category_emphasis = "⚠️ **Completion course**: Finish the entire prescribed amount, even if you feel better."
            elif category == "Pain Reliever":
                category_emphasis = "ℹ️ **Pain management**: Take only when needed. Use the lowest effective dose."
            elif category == "Maintenance":
                category_emphasis = "🕒 **Consistency**: Take at the same time every day for maximum effectiveness. Do not skip doses."
                
            med_instructions = []
            if category_emphasis:
                med_instructions.append(category_emphasis)
            med_instructions.extend(data["instructions"])
            
            # Sub-bullet points for this drug
            instructions_block = f"**{med.capitalize()} Instructions**:\n" + "\n".join([f"- {inst}" for inst in med_instructions[:4]])
            instructions_list.append(instructions_block)
            
            warnings_list.append(f"**{med.capitalize()} Warnings**:\n{data['warnings']}")
        else:
            # Fallback for unknown medication names (matches the general category rule)
            all_verified = False
            
            explanations.append(f"**{med.capitalize()}**:\nThis medication was recognized, but is not in our primary local drug directory. It is prescribed for your health condition under clinical guidelines.")
            
            fallback_instructions = [
                "⚠️ **Clinical direction**: Take this medication exactly as directed by your prescribing physician.",
                "Do not alter your dosage or stop taking the medication without consulting your doctor.",
                "Read the patient information leaflet provided by your pharmacist for specific food/liquid guidelines.",
                "If you miss a dose, refer to the pharmacist instructions or call your doctor."
            ]
            instructions_block = f"**{med.capitalize()} Instructions**:\n" + "\n".join([f"- {inst}" for inst in fallback_instructions])
            instructions_list.append(instructions_block)
            
            warnings_list.append(f"**{med.capitalize()} Warnings**:\nPlease consult your doctor or pharmacist regarding potential side effects, drug-drug interactions, and warnings associated with this medication.")
            
    # Combine lists
    title_names = ", ".join(names_cap)
    title = f"Medication Overview for {title_names}"
    
    combined_explanation = "\n\n".join(explanations)
    combined_instructions = "\n\n".join(instructions_list)
    combined_warnings = "\n\n".join(warnings_list)
    
    safety_status = "Verified" if all_verified else "Caution Required"
    
    return {
        "title": title,
        "simple_explanation": combined_explanation,
        "instructions": combined_instructions,
        "warnings": combined_warnings,
        "professional_reminder": "This information is intended to help explain your doctor's prescription. It is NOT a substitute for professional medical advice, diagnosis, treatment, or consultation. Always verify details with a qualified healthcare professional.",
        "safety_status": safety_status
    }
