import unittest

from agent_server import process_prescription_input


class AgentWorkflowTests(unittest.TestCase):
    def test_process_prescription_input_returns_structured_output(self):
        result = process_prescription_input("Amoxicillin 500mg, take 1 capsule 3 times daily for 7 days")

        self.assertIsInstance(result, dict)
        self.assertIn("display_heading", result)
        self.assertIn("explanation", result)
        self.assertIn("warnings", result)
        self.assertIn("professional_note", result)
        self.assertIn("amoxicillin", result["explanation"].lower())

    def test_invalid_input_raises_value_error(self):
        with self.assertRaises(ValueError):
            process_prescription_input("   ")


if __name__ == "__main__":
    unittest.main()
