"""
Agent-style workflow orchestration for the MedTranslate application.

This module introduces a lightweight multi-step agent pattern where each agent
handles a single responsibility in the prescription interpretation pipeline.
"""

from __future__ import annotations

from typing import Any, Dict

from communicator import format_interpretation
from med_interpreter import interpret_prescription
from med_parser import parse_medication_data
from security import sanitize_text, validate_prescription_input


class BaseAgent:
    """Simple base class for workflow agents."""

    name: str = "base-agent"

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError


class InputAgent(BaseAgent):
    """Cleans and validates the raw prescription text."""

    name = "input-agent"

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        raw_text = state.get("raw_text", "")
        sanitized_text = sanitize_text(raw_text)
        is_valid, err_msg = validate_prescription_input(sanitized_text)

        if not is_valid:
            raise ValueError(err_msg)

        state["sanitized_text"] = sanitized_text
        return state


class ParsingAgent(BaseAgent):
    """Extracts medication candidates from the normalized text."""

    name = "parsing-agent"

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        sanitized_text = state.get("sanitized_text", "")
        medications = parse_medication_data(sanitized_text)
        state["medications"] = medications
        return state


class InterpretationAgent(BaseAgent):
    """Creates a clinical explanation based on the parsed medication list."""

    name = "interpretation-agent"

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        medications = state.get("medications", [])
        interpretation = interpret_prescription(medications)
        state["interpretation"] = interpretation
        return state


class FormattingAgent(BaseAgent):
    """Transforms the interpretation into UI-friendly output."""

    name = "formatting-agent"

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        interpretation = state.get("interpretation", {})
        formatted_output = format_interpretation(interpretation)
        state["formatted_output"] = formatted_output
        return state


class PrescriptionWorkflowOrchestrator:
    """Coordinates the agent pipeline for prescription decoding."""

    def __init__(self) -> None:
        self.agents = [
            InputAgent(),
            ParsingAgent(),
            InterpretationAgent(),
            FormattingAgent(),
        ]

    def run(self, raw_text: str) -> Dict[str, Any]:
        state: Dict[str, Any] = {"raw_text": raw_text}

        for agent in self.agents:
            state = agent.run(state)

        if not state.get("formatted_output"):
            raise ValueError("The workflow did not produce a valid output.")

        return state["formatted_output"]
