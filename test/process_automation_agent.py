from asyncio import Transport
from datetime import datetime

class ProcessAutomationAgent:
    """A lightweight example of process decision logic for a permit automation pilot.
    Supports validation, risk assessment, human override, and audit logging.

    Author: sahdevas
    Organisation: Transport for NSW
    Date: 2026-05-28

   Automates decision-making for permit and approval cases.

    Decision priority order:
        1. Validation failure  → reject
        2. Human override      → apply override action
        3. Missing documents   → request documents
        4. High risk / flagged → escalate to human
        5. Amount above limit  → request manager approval
        6. All checks pass     → auto approve
 """
    def __init__(self, config=None):
        self.config = config or {
            "manager_approval_threshold": 10000,
            "high_risk_keywords": ["hazard", "security", "enviro"],
        }

    def validate_case(self, case_data):
        errors = []
        required_fields = ["case_id", "permit_type", "amount", "has_documents"]
        for field in required_fields:
            if field not in case_data:
                errors.append(f"Missing required field: {field}")

        if "amount" in case_data and case_data["amount"] is not None:
            if not isinstance(case_data["amount"], (int, float)) or case_data["amount"] < 0:
                errors.append("Amount must be a positive number")

        return errors

    def needs_human_review(self, case_data):
        description = case_data.get("description", "").lower()
        if any(keyword in description for keyword in self.config["high_risk_keywords"]):
            return True
        if case_data.get("risk_flags", False):
            return True
        return False

    def evaluate_case(self, case_data, human_override_action=None):
        errors = self.validate_case(case_data)
        if errors:
            return {
                "case_id": case_data.get("case_id"),
                "status": "validation_failed",
                "action": "reject",
                "reason": "; ".join(errors),
                "audit": self.build_audit_record(case_data, "reject", "validation_failed"),
            }

        if human_override_action:
            return {
                "case_id": case_data["case_id"],
                "status": "override_applied",
                "action": human_override_action,
                "reason": "human_override",
                "audit": self.build_audit_record(case_data, human_override_action, "human_override"),
            }

        if not case_data.get("has_documents", False):
            return {
                "case_id": case_data["case_id"],
                "status": "pending_documents",
                "action": "request_documents",
                "reason": "missing_documents",
                "audit": self.build_audit_record(case_data, "request_documents", "missing_documents"),
            }

        if self.needs_human_review(case_data):
            return {
                "case_id": case_data["case_id"],
                "status": "requires_human_review",
                "action": "escalate_to_human",
                "reason": "high_risk_or_flagged",
                "audit": self.build_audit_record(case_data, "escalate_to_human", "high_risk_or_flagged"),
            }

        if case_data.get("amount", 0) >= self.config["manager_approval_threshold"]:
            return {
                "case_id": case_data["case_id"],
                "status": "requires_manager_approval",
                "action": "request_manager_approval",
                "reason": "amount_above_threshold",
                "audit": self.build_audit_record(case_data, "request_manager_approval", "amount_above_threshold"),
            }

        return {
            "case_id": case_data["case_id"],
            "status": "approved",
            "action": "auto_approve",
            "reason": "normal_processing",
            "audit": self.build_audit_record(case_data, "auto_approve", "normal_processing"),
        }

    def build_audit_record(self, case_data, action, reason):
        return {
            "case_id": case_data.get("case_id"),
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "action": action,
            "reason": reason,
            "permit_type": case_data.get("permit_type"),
            "amount": case_data.get("amount"),
        }
