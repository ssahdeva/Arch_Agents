import unittest
from process_automation_agent import ProcessAutomationAgent

class ProcessAutomationAgentTests(unittest.TestCase):
    def setUp(self):
        self.agent = ProcessAutomationAgent()

    def test_auto_approves_low_risk_case(self):
        case_data = {
            "case_id": "CASE-001",
            "permit_type": "maintenance",
            "amount": 1200,
            "has_documents": True,
            "description": "Routine equipment maintenance",
        }

        result = self.agent.evaluate_case(case_data)
        self.assertEqual(result["action"], "auto_approve")
        self.assertEqual(result["status"], "approved")

    def test_requests_documents_when_missing(self):
        case_data = {
            "case_id": "CASE-002",
            "permit_type": "construction",
            "amount": 5000,
            "has_documents": False,
            "description": "Permit for minor construction work",
        }

        result = self.agent.evaluate_case(case_data)
        self.assertEqual(result["action"], "request_documents")
        self.assertEqual(result["status"], "pending_documents")
        self.assertIn("missing_documents", result["reason"])

    def test_escalates_high_risk_cases(self):
        case_data = {
            "case_id": "CASE-003",
            "permit_type": "security",
            "amount": 3000,
            "has_documents": True,
            "description": "Security-sensitive site access",
            "risk_flags": True,
        }

        result = self.agent.evaluate_case(case_data)
        self.assertEqual(result["action"], "escalate_to_human")
        self.assertEqual(result["status"], "requires_human_review")

    def test_requires_manager_approval_for_large_amounts(self):
        case_data = {
            "case_id": "CASE-004",
            "permit_type": "contract",
            "amount": 15000,
            "has_documents": True,
            "description": "Large contract approval",
        }

        result = self.agent.evaluate_case(case_data)
        self.assertEqual(result["action"], "request_manager_approval")
        self.assertEqual(result["status"], "requires_manager_approval")

    def test_human_override_applies_immediately(self):
        case_data = {
            "case_id": "CASE-005",
            "permit_type": "renewal",
            "amount": 999,
            "has_documents": True,
            "description": "Simple renewal",
        }

        result = self.agent.evaluate_case(case_data, human_override_action="manual_hold")
        self.assertEqual(result["action"], "manual_hold")
        self.assertEqual(result["status"], "override_applied")
        self.assertEqual(result["reason"], "human_override")

    def test_validation_failure_when_required_fields_missing(self):
        case_data = {
            "case_id": "CASE-006",
            "amount": 2500,
            "has_documents": True,
        }

        result = self.agent.evaluate_case(case_data)
        self.assertEqual(result["status"], "validation_failed")
        self.assertEqual(result["action"], "reject")
        self.assertIn("Missing required field", result["reason"])

if __name__ == "__main__":
    unittest.main()
