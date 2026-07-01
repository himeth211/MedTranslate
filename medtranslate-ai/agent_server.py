"""
Agent Server module: The central orchestrator ("brain") of the prescription translation workflow.
"""

from agent_workflow import PrescriptionWorkflowOrchestrator


_workflow = PrescriptionWorkflowOrchestrator()


def process_prescription_input(raw_text: str) -> dict:
    """
    Runs the prescription decoding workflow through a lightweight agent-style pipeline.

    Raises:
        ValueError: For safety violations, empty inputs, or validation errors.
    """
    if not raw_text or not raw_text.strip():
        raise ValueError("Prescription text cannot be empty.")

    return _workflow.run(raw_text)
