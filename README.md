# MedTranslate AI: Intelligent Prescription Decoder

MedTranslate AI is a secure, agent-based Streamlit application designed to simplify complex prescription information. It acts as an autonomous assistant, parsing unstructured medication text into clear, actionable insights without providing medical advice.

## 1. Problem Statement & Personal Motivation
Prescription management is prone to error. Patients often struggle to decipher dense clinical notes, leading to adherence issues. My motivation arose from a personal experience managing multiple medications; I was frustrated by the need to repeatedly search for drug names, only to be overwhelmed by inconsistent results and unsolicited, potentially dangerous dosage recommendations from search engines. 

MedTranslate was built to resolve this, prioritizing patient safety by providing accurate, educational, and warning-oriented content while strictly avoiding treatment recommendations or dosage suggestions.

## 2. Agents: Why Agents?
Traditional scripts are too rigid for medical terminology. MedTranslate uses a modular, workflow-based agent architecture to provide iterative reasoning and context-awareness. The system separates the workflow into distinct stages:
* **InputAgent:** Sanitizes and validates text.
* **ParsingAgent:** Extracts and normalizes medication names.
* **InterpretationAgent:** Generates plain-language clinical explanations.
* **FormattingAgent:** Structures the final UI-friendly output.

By focusing on parsing rather than prescribing, the agent ensures that the output is an educational translation of provided data rather than an AI-generated medical recommendation.

## 3. Architecture & Build Philosophy
The system is built on a "manual-first" development approach to ensure the reasoning engine is 100% robust.
* **Frontend:** Streamlit, chosen for rapid, iterative development.
* **Core Logic:** Python, utilizing modular libraries for data structuring.
* **Extensibility:** The architecture uses a "plug-and-play" structure, allowing for the future integration of OCR engines to handle physical scanning without modifying the core logic. 

## 4. Project Structure
The application is organized into a modular pipeline:
* `app.py`: Streamlit-based user interface.
* `agent_server.py`: Main orchestration entry point.
* `agent_workflow.py`: Implementation of the multi-stage agent processing.
* `security.py`: Logic for safety, input sanitization, and PII masking.
* `med_parser.py`: Extracts and normalizes medication data.
* `med_interpreter.py`: Clinical explanation and warning generation.
* `communicator.py`: Formats processed data for the UI.
* `Dockerfile` / `requirements.txt`: Environment and containerization setup.

## 5. Running the Application

### Run Locally:
```bash
pip install -r requirements.txt
streamlit run app.py
