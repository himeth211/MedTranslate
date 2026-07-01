# MedTranslate AI – Prescription Decoder

MedTranslate AI is a beginner-friendly, secure Streamlit web application that explains prescription text in plain language.

The app follows a lightweight agent-style workflow so it can be presented as a capstone project with a clearer architecture story.

## Features

- Secure text sanitization and validation
- Medication parsing and normalization
- Plain-language clinical explanation generation
- A modular workflow that can be extended into a richer multi-agent design

## Architecture

The project is now organized around a simple agent-style pipeline:

1. InputAgent – sanitizes and validates the prescription text
2. ParsingAgent – extracts medication names from the input
3. InterpretationAgent – generates a plain-language explanation
4. FormattingAgent – converts the result into UI-friendly output

## File Structure

```text
medtranslate-ai/
├── app.py                  # Streamlit UI
├── agent_server.py         # Main orchestration entrypoint
├── agent_workflow.py       # Lightweight agent workflow implementation
├── med_parser.py           # Medication parsing and normalization
├── med_interpreter.py      # Clinical explanation logic
├── communicator.py         # Output formatting for the UI
├── security.py             # Validation and PII masking
├── requirements.txt        # Project dependencies
├── Dockerfile              # Container deployment setup
├── .dockerignore           # Docker build exclusions
├── tests/                  # Basic workflow regression tests
└── README.md               # Documentation
```

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run with Docker

```bash
docker build -t medtranslate-ai .
docker run -p 8501:8501 medtranslate-ai
```

## Capstone presentation notes

This version is suitable for showcasing:
- A clear agent-like architecture
- Security-aware input handling
- An application that is deployable locally or in containers
- A foundation that can evolve into a more advanced multi-agent or MCP-based system
