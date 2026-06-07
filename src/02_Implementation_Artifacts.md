# Process Automation Agent - Implementation Artifacts
**Purpose**: Concrete technical specifications for development team  
**Status**: Template/Reference  
**Last Updated**: May 27, 2026

---

## 1. DATA SCHEMAS

### 1.1 Application Data Schema (License Renewal)

```json
{
  "application": {
    "id": "APP-2026-05-12345",
    "type": "license_renewal",
    "applicant_id": "APP-ID-98765",
    "submission_date": "2026-05-27T10:30:00Z",
    "status": "received",
    "priority": "routine",
    
    "applicant_info": {
      "first_name": "John",
      "last_name": "Smith",
      "date_of_birth": "1980-06-15",
      "driver_license_number": "DL-123456789",
      "email": "john.smith@example.com",
      "phone": "+61412345678",
      "address": {
        "street": "123 Main St",
        "suburb": "Sydney",
        "state": "NSW",
        "postcode": "2000",
        "country": "AU"
      }
    },
    
    "current_license": {
      "license_number": "DL-123456789",
      "license_type": "car",
      "issued_date": "2020-06-15",
      "expiry_date": "2026-06-15",
      "status": "active",
      "restrictions": []
    },
    
    "renewal_request": {
      "license_type": "car",
      "requested_expiry_years": 5,
      "address_change": false,
      "medical_declaration": "no_conditions",
      "vision_test_required": false,
      "testing_exemption_code": null
    },
    
    "documents": [
      {
        "document_id": "DOC-001",
        "type": "identity_proof",
        "file_name": "passport.pdf",
        "upload_date": "2026-05-27T10:32:00Z",
        "status": "received",
        "verified": true
      },
      {
        "document_id": "DOC-002",
        "type": "address_proof",
        "file_name": "utility_bill.pdf",
        "upload_date": "2026-05-27T10:33:00Z",
        "status": "received",
        "verified": true
      }
    ],
    
    "payment_info": {
      "amount_due": 125.00,
      "currency": "AUD",
      "payment_date": "2026-05-27T10:35:00Z",
      "transaction_id": "TXN-2026-05-99999",
      "payment_status": "completed",
      "payment_method": "credit_card"
    },
    
    "metadata": {
      "source_system": "citizen_portal",
      "ip_address": "192.168.1.1",
      "user_agent": "Mozilla/5.0...",
      "submission_channel": "online"
    }
  }
}
```

### 1.2 Decision Record Schema

```json
{
  "decision_record": {
    "id": "DEC-2026-05-00001",
    "application_id": "APP-2026-05-12345",
    "agent_id": "AGENT-RENEWAL-001",
    "decision_timestamp": "2026-05-27T10:40:00Z",
    "decision_type": "approve",
    "confidence_score": 0.95,
    
    "rule_evaluation": {
      "rules_applied": [
        {
          "rule_id": "R001",
          "rule_name": "License Currently Valid",
          "expression": "current_license.status == 'active'",
          "result": "pass",
          "weight": 0.15
        },
        {
          "rule_id": "R002",
          "rule_name": "No Disqualifying Events",
          "expression": "disqualifying_events.count() == 0",
          "result": "pass",
          "weight": 0.30
        },
        {
          "rule_id": "R003",
          "rule_name": "Payment Received",
          "expression": "payment_info.payment_status == 'completed'",
          "result": "pass",
          "weight": 0.20
        },
        {
          "rule_id": "R004",
          "rule_name": "Documents Complete",
          "expression": "documents_verified_count >= required_documents",
          "result": "pass",
          "weight": 0.20
        },
        {
          "rule_id": "R005",
          "rule_name": "No Recent Violations",
          "expression": "days_since_last_violation > 180",
          "result": "pass",
          "weight": 0.15
        }
      ],
      "overall_score": 0.95,
      "decision_rationale": "All eligibility criteria met. No disqualifying events. Payment received and verified."
    },
    
    "action": {
      "action_type": "issue_renewal",
      "execution_status": "pending",
      "execution_timestamp": null,
      "parameters": {
        "renewal_years": 5,
        "new_expiry_date": "2031-06-15",
        "conditions": [],
        "fee_amount": 125.00
      }
    },
    
    "audit": {
      "created_by": "AGENT-RENEWAL-001",
      "created_at": "2026-05-27T10:40:00Z",
      "modified_by": null,
      "modified_at": null,
      "audit_trail_entries": [
        {
          "timestamp": "2026-05-27T10:40:01Z",
          "action": "rule_evaluation_started",
          "details": "Evaluating 5 rules for applicant APP-ID-98765"
        },
        {
          "timestamp": "2026-05-27T10:40:02Z",
          "action": "external_api_call",
          "api_name": "police_check_service",
          "status": "success",
          "response_time_ms": 450
        },
        {
          "timestamp": "2026-05-27T10:40:05Z",
          "action": "decision_made",
          "decision": "approve",
          "confidence": 0.95
        }
      ]
    }
  }
}
```

### 1.3 Permit Application Schema

```json
{
  "permit_application": {
    "id": "PERMIT-2026-05-00001",
    "type": "transport_permit",
    "permit_class": "regular_service",
    "submission_date": "2026-05-27T09:00:00Z",
    
    "applicant": {
      "organization_name": "Blue Line Transport",
      "abn": "12345678901",
      "contact_person": "Jane Doe",
      "contact_email": "jane@bluelinetransport.com",
      "contact_phone": "+61298765432"
    },
    
    "service_details": {
      "route_description": "Sydney CBD to Airport",
      "frequency": "hourly",
      "operating_hours": "05:00-23:00",
      "estimated_passengers_daily": 500,
      "vehicle_type": "coach",
      "vehicle_count": 3,
      "service_start_date": "2026-07-01",
      "contract_duration_months": 24
    },
    
    "vehicle_fleet": [
      {
        "registration": "ABC123",
        "type": "coach_40_seat",
        "manufacture_year": 2024,
        "safety_certificate_expiry": "2027-06-30",
        "insurance_expiry": "2027-01-15"
      }
    ],
    
    "drivers": [
      {
        "name": "Robert Johnson",
        "license_number": "DL-987654321",
        "license_type": "coach",
        "license_valid": true,
        "nda_agreement": true,
        "criminal_history_check": "clear"
      }
    ],
    
    "compliance": {
      "insurance_certificate_provided": true,
      "safety_audit_completed": true,
      "worker_safety_plan_approved": true,
      "accessibility_standards_certified": true,
      "environmental_assessment_completed": true
    },
    
    "documents": [
      {
        "type": "insurance_certificate",
        "file_id": "FILE-001",
        "upload_date": "2026-05-27T09:15:00Z",
        "verified": true
      },
      {
        "type": "safety_audit_report",
        "file_id": "FILE-002",
        "upload_date": "2026-05-27T09:20:00Z",
        "verified": true
      }
    ]
  }
}
```

---

## 2. API CONTRACTS

### 2.1 Application Submission API

```yaml
POST /api/v1/applications/submit
Content-Type: application/json
Authorization: Bearer {token}

Request:
{
  "application_type": "license_renewal",
  "applicant_id": "APP-ID-98765",
  "data": { ... },  # Full application schema from 1.1
  "documents": [ ... ]
}

Response 202 Accepted:
{
  "application_id": "APP-2026-05-12345",
  "status": "received",
  "submission_date": "2026-05-27T10:30:00Z",
  "next_steps": "Application submitted for processing. You will receive an update within 2 hours.",
  "reference_url": "https://portal.transport.nsw.gov.au/applications/APP-2026-05-12345"
}

Response 400 Bad Request:
{
  "error_code": "VALIDATION_ERROR",
  "message": "One or more fields failed validation",
  "errors": [
    {
      "field": "documents",
      "message": "At least one identity proof document required"
    }
  ]
}
```

### 2.2 Decision Query API

```yaml
GET /api/v1/applications/{application_id}/decision
Authorization: Bearer {token}

Response 200 OK:
{
  "application_id": "APP-2026-05-12345",
  "decision": {
    "decision_id": "DEC-2026-05-00001",
    "decision_type": "approve",
    "decision_date": "2026-05-27T10:40:00Z",
    "status": "executed",
    "confidence_score": 0.95,
    "processed_by": "AGENT-RENEWAL-001"
  },
  "outcome": {
    "action": "issue_renewal",
    "new_license": {
      "license_number": "DL-123456789",
      "issue_date": "2026-05-27",
      "expiry_date": "2031-06-15"
    },
    "download_url": "https://api.transport.nsw.gov.au/licenses/DL-123456789/pdf"
  }
}

Response 202 Accepted (Still Processing):
{
  "application_id": "APP-2026-05-12345",
  "status": "processing",
  "estimated_decision_date": "2026-05-27T15:00:00Z",
  "message": "Your application is being reviewed. Please check back later."
}

Response 404 Not Found:
{
  "error_code": "APPLICATION_NOT_FOUND",
  "message": "Application APP-INVALID-99999 not found"
}
```

### 2.3 Agent Evaluation Webhook

```yaml
POST https://agent-service/api/v1/evaluate
Content-Type: application/json

Request:
{
  "event_type": "application_received",
  "event_id": "EVT-2026-05-00001",
  "timestamp": "2026-05-27T10:30:00Z",
  "payload": {
    "application_id": "APP-2026-05-12345",
    "application_data": { ... }  # Full application object
  }
}

Response 202 Accepted:
{
  "event_id": "EVT-2026-05-00001",
  "processing_status": "queued",
  "agent_id": "AGENT-RENEWAL-001",
  "decision_expected_by": "2026-05-27T10:50:00Z"
}
```

### 2.4 Rules Management API

```yaml
GET /api/v1/rules
Authorization: Bearer {admin_token}

Response 200 OK:
{
  "rules": [
    {
      "rule_id": "R001",
      "name": "License Currently Valid",
      "version": "1.2",
      "enabled": true,
      "weight": 0.15,
      "created_date": "2026-01-15",
      "last_modified": "2026-05-20",
      "modified_by": "admin_user_001",
      "rule_set": "license_renewal"
    }
  ],
  "total_count": 15,
  "applied_rule_set": "license_renewal"
}

---

POST /api/v1/rules
Authorization: Bearer {admin_token}

Request:
{
  "name": "New Rule: Recent Suspension Check",
  "rule_set": "license_renewal",
  "weight": 0.25,
  "enabled": false,  # Enable after testing
  "rule_definition": {
    "type": "condition_check",
    "expression": "suspension_count_in_last_12_months == 0",
    "failure_action": "route_to_specialist",
    "pass_message": "No recent suspensions found",
    "fail_message": "Recent suspension detected - requires manual review"
  }
}

Response 201 Created:
{
  "rule_id": "R016",
  "status": "created",
  "message": "Rule created successfully. It is currently disabled and ready for testing."
}

---

PUT /api/v1/rules/{rule_id}
Authorization: Bearer {admin_token}

Request:
{
  "enabled": true,  # Enable rule after testing
  "version": "1.3"
}

Response 200 OK:
{
  "rule_id": "R016",
  "status": "updated",
  "message": "Rule updated successfully"
}
```

### 2.5 Audit Log Query API

```yaml
GET /api/v1/applications/{application_id}/audit
Authorization: Bearer {authorized_user}

Query Parameters:
- action_type: filter by action type (optional)
- date_from: start date ISO8601 (optional)
- date_to: end date ISO8601 (optional)

Response 200 OK:
{
  "application_id": "APP-2026-05-12345",
  "audit_entries": [
    {
      "timestamp": "2026-05-27T10:30:00Z",
      "action": "application_received",
      "user_id": "PORTAL-USER-123",
      "details": "Application submitted via citizen portal",
      "status": "success"
    },
    {
      "timestamp": "2026-05-27T10:40:00Z",
      "action": "agent_evaluation_started",
      "user_id": "AGENT-RENEWAL-001",
      "details": "Automated evaluation initiated",
      "status": "success"
    },
    {
      "timestamp": "2026-05-27T10:40:02Z",
      "action": "external_api_call",
      "user_id": "AGENT-RENEWAL-001",
      "details": "Police check API called",
      "external_service": "police_check_service",
      "response_time_ms": 450,
      "status": "success"
    },
    {
      "timestamp": "2026-05-27T10:40:05Z",
      "action": "decision_made",
      "user_id": "AGENT-RENEWAL-001",
      "details": "Approve decision made",
      "decision_type": "approve",
      "confidence": 0.95,
      "status": "success"
    },
    {
      "timestamp": "2026-05-27T10:41:00Z",
      "action": "renewal_issued",
      "user_id": "AGENT-RENEWAL-001",
      "details": "New license issued",
      "new_license_number": "DL-123456789",
      "status": "success"
    }
  ],
  "total_count": 5
}
```

---

## 3. RULE DEFINITIONS

### 3.1 Rule Example: License Renewal - Rule Set (JSON Format)

```json
{
  "rule_set_id": "RS-LICENSE-RENEWAL-v1.2",
  "name": "License Renewal Eligibility",
  "application_type": "license_renewal",
  "version": "1.2",
  "effective_date": "2026-06-01",
  "description": "Determines eligibility for automatic license renewal",
  
  "rules": [
    {
      "rule_id": "R001",
      "sequence": 1,
      "name": "License Currently Valid",
      "description": "Check if current license is active and not expired",
      "priority": "critical",
      "weight": 0.15,
      "enabled": true,
      
      "condition": {
        "type": "and",
        "conditions": [
          {
            "field": "current_license.status",
            "operator": "equals",
            "value": "active"
          },
          {
            "field": "current_license.expiry_date",
            "operator": "greater_than_or_equal",
            "value": "${submission_date}"
          }
        ]
      },
      
      "on_pass": {
        "weight_contribution": 0.15,
        "next_rule": "R002"
      },
      
      "on_fail": {
        "action": "reject",
        "reason": "License is not currently valid",
        "next_rule": null
      }
    },
    
    {
      "rule_id": "R002",
      "sequence": 2,
      "name": "No Disqualifying Events",
      "description": "Check for disqualifying criminal history or license suspensions",
      "priority": "critical",
      "weight": 0.30,
      "enabled": true,
      
      "condition": {
        "type": "and",
        "conditions": [
          {
            "source": "police_check_service",
            "query": "applicant_id",
            "expected_field": "criminal_history",
            "operator": "equals",
            "value": "clear"
          },
          {
            "field": "suspension_count_in_last_10_years",
            "operator": "equals",
            "value": 0
          }
        ]
      },
      
      "on_pass": {
        "weight_contribution": 0.30,
        "next_rule": "R003"
      },
      
      "on_fail": {
        "action": "route_to_specialist",
        "queue": "specialist_review",
        "reason": "Disqualifying event detected - requires manual review",
        "next_rule": null
      }
    },
    
    {
      "rule_id": "R003",
      "sequence": 3,
      "name": "Payment Received",
      "description": "Verify that renewal fee has been paid",
      "priority": "critical",
      "weight": 0.20,
      "enabled": true,
      
      "condition": {
        "type": "and",
        "conditions": [
          {
            "field": "payment_info.payment_status",
            "operator": "equals",
            "value": "completed"
          },
          {
            "field": "payment_info.amount_due",
            "operator": "equals",
            "value": "${expected_fee}"
          }
        ]
      },
      
      "on_pass": {
        "weight_contribution": 0.20,
        "next_rule": "R004"
      },
      
      "on_fail": {
        "action": "request_information",
        "message": "Payment not received or incorrect amount",
        "next_rule": null,
        "retry_after_days": 7
      }
    },
    
    {
      "rule_id": "R004",
      "sequence": 4,
      "name": "Required Documents Received",
      "description": "Verify all required documents have been submitted",
      "priority": "high",
      "weight": 0.20,
      "enabled": true,
      
      "condition": {
        "type": "and",
        "conditions": [
          {
            "field": "documents_submitted",
            "operator": "contains",
            "value": "identity_proof"
          },
          {
            "field": "documents_submitted",
            "operator": "contains",
            "value": "address_proof"
          },
          {
            "field": "documents_verified_count",
            "operator": "greater_than_or_equal",
            "value": 2
          }
        ]
      },
      
      "on_pass": {
        "weight_contribution": 0.20,
        "next_rule": "R005"
      },
      
      "on_fail": {
        "action": "request_information",
        "message": "Required documents are missing or unverified",
        "required_documents": ["identity_proof", "address_proof"],
        "next_rule": null,
        "retry_after_days": 14
      }
    },
    
    {
      "rule_id": "R005",
      "sequence": 5,
      "name": "No Recent Violations",
      "description": "Check for traffic violations in last 180 days",
      "priority": "medium",
      "weight": 0.15,
      "enabled": true,
      
      "condition": {
        "type": "or",
        "conditions": [
          {
            "field": "recent_violations_count",
            "operator": "equals",
            "value": 0
          },
          {
            "field": "days_since_last_violation",
            "operator": "greater_than",
            "value": 180
          }
        ]
      },
      
      "on_pass": {
        "weight_contribution": 0.15,
        "next_rule": null
      },
      
      "on_fail": {
        "action": "route_to_specialist",
        "queue": "specialist_review",
        "reason": "Recent violations detected",
        "next_rule": null
      }
    }
  ],
  
  "final_decision": {
    "approval_threshold": 0.90,
    "decisions": [
      {
        "weight_range": [0.95, 1.0],
        "action": "auto_approve",
        "confidence": "very_high"
      },
      {
        "weight_range": [0.80, 0.95],
        "action": "auto_approve",
        "confidence": "high"
      },
      {
        "weight_range": [0.70, 0.80],
        "action": "route_to_specialist",
        "confidence": "medium"
      },
      {
        "weight_range": [0.0, 0.70],
        "action": "reject_or_escalate",
        "confidence": "low"
      }
    ]
  }
}
```

### 3.2 Rule Example: YAML Format (Rules as Code)

```yaml
---
rule_set: license_renewal_v1
description: Automated renewal eligibility rules

rules:
  - id: R001
    name: Active License Check
    condition: |
      current_license.status == "active" and 
      current_license.expiry_date >= today()
    action:
      on_pass: continue
      on_fail: reject
    message: License must be currently active
    weight: 0.15

  - id: R002
    name: Criminal History Check
    condition: |
      police_check.criminal_history == "clear" and
      suspension_count == 0
    action:
      on_pass: continue
      on_fail: route_to_specialist
    external_service: police_check_api
    message: Disqualifying event detected
    weight: 0.30

  - id: R003
    name: Payment Validation
    condition: |
      payment.status == "completed" and
      payment.amount == renewal_fee
    action:
      on_pass: continue
      on_fail: request_payment
    message: Payment not received
    weight: 0.20

  - id: R004
    name: Document Completeness
    condition: |
      documents["identity_proof"].verified == true and
      documents["address_proof"].verified == true
    action:
      on_pass: continue
      on_fail: request_documents
    required_docs: ["identity_proof", "address_proof"]
    message: Required documents missing
    weight: 0.20

  - id: R005
    name: Traffic Violations
    condition: |
      violation_count_180_days == 0
    action:
      on_pass: approve
      on_fail: route_to_specialist
    message: Recent violations on record
    weight: 0.15

approval_threshold: 0.90
```

### 3.3 Rule Example: DSL Format (Drools-like)

```
package org.transport.renewal.rules;

import org.transport.model.ApplicationContext;
import org.transport.model.DecisionResult;

rule "Active License"
  salience 100
  when
    $app : ApplicationContext(
      currentLicense.status == "active",
      currentLicense.expiryDate >= now()
    )
  then
    $app.addRuleResult("R001", true, 0.15);
    $app.setDecisionPath("continue");
end

rule "Criminal History Clear"
  salience 100
  when
    $app : ApplicationContext(
      policeCheck.criminalHistory == "clear",
      suspensionCount == 0
    )
  then
    $app.addRuleResult("R002", true, 0.30);
    $app.setDecisionPath("continue");
end

rule "Criminal History Found"
  salience 100
  when
    $app : ApplicationContext(
      policeCheck.criminalHistory != "clear" ||
      suspensionCount > 0
    )
  then
    $app.addRuleResult("R002", false, 0.0);
    $app.setDecisionPath("route_to_specialist");
end

rule "Final Decision: Auto Approve"
  salience 1
  when
    $app : ApplicationContext(
      totalScore >= 0.90,
      decisionPath != "route_to_specialist"
    )
  then
    $app.setFinalDecision("approve");
    $app.setConfidence(getTotalScore($app));
end
```

---

## 4. EVENT DEFINITIONS

### 4.1 Event Schema

```json
{
  "event": {
    "event_id": "EVT-2026-05-00001",
    "event_type": "application_received",
    "aggregate_type": "application",
    "aggregate_id": "APP-2026-05-12345",
    "timestamp": "2026-05-27T10:30:00Z",
    "version": 1,
    "source": "citizen_portal",
    "correlation_id": "CORR-2026-05-00001",
    
    "payload": {
      "application_id": "APP-2026-05-12345",
      "application_type": "license_renewal",
      "applicant_id": "APP-ID-98765",
      "submission_date": "2026-05-27T10:30:00Z"
    },
    
    "metadata": {
      "source_system": "citizen_portal",
      "initiated_by": "PORTAL-USER-123",
      "initiated_at": "2026-05-27T10:30:00Z",
      "environment": "production"
    }
  }
}
```

### 4.2 Event Stream Definition

```yaml
events:
  - event_type: application_received
    description: New application submitted
    trigger_source: citizen_portal
    action_required_by: agent
    
  - event_type: documents_verified
    description: All required documents verified
    trigger_source: document_service
    action_required_by: agent
    
  - event_type: payment_completed
    description: Application fee payment received
    trigger_source: payment_system
    action_required_by: agent
    
  - event_type: police_check_completed
    description: Police background check results received
    trigger_source: external_api
    action_required_by: agent
    
  - event_type: agent_decision_made
    description: Agent made a decision on application
    trigger_source: process_automation_agent
    action_required_by: execution_service
    
  - event_type: decision_executed
    description: Decision action completed
    trigger_source: execution_service
    action_required_by: notification_service
    
  - event_type: applicant_notified
    description: Applicant notified of decision
    trigger_source: notification_service
    action_required_by: none
```

---

## 5. DATABASE SCHEMA

### 5.1 Core Tables (SQL DDL)

```sql
-- Applications table
CREATE TABLE applications (
    application_id VARCHAR(50) PRIMARY KEY,
    application_type VARCHAR(50) NOT NULL,
    applicant_id VARCHAR(50) NOT NULL,
    submission_date TIMESTAMP NOT NULL,
    status VARCHAR(20) NOT NULL,
    priority VARCHAR(20),
    data JSON NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_applicant (applicant_id),
    INDEX idx_status (status),
    INDEX idx_submission_date (submission_date)
);

-- Decisions table
CREATE TABLE decisions (
    decision_id VARCHAR(50) PRIMARY KEY,
    application_id VARCHAR(50) NOT NULL,
    agent_id VARCHAR(50) NOT NULL,
    decision_type VARCHAR(50) NOT NULL,
    confidence_score DECIMAL(3,2) NOT NULL,
    rules_applied JSON NOT NULL,
    execution_status VARCHAR(20),
    decision_timestamp TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (application_id) REFERENCES applications(application_id),
    INDEX idx_application (application_id),
    INDEX idx_agent (agent_id)
);

-- Audit log table
CREATE TABLE audit_log (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    application_id VARCHAR(50) NOT NULL,
    action_type VARCHAR(100) NOT NULL,
    user_id VARCHAR(50),
    agent_id VARCHAR(50),
    details JSON,
    status VARCHAR(20),
    timestamp TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_application (application_id),
    INDEX idx_timestamp (timestamp)
);

-- Rules table
CREATE TABLE rules (
    rule_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    rule_set VARCHAR(100) NOT NULL,
    version VARCHAR(20),
    enabled BOOLEAN DEFAULT TRUE,
    weight DECIMAL(3,2),
    rule_definition JSON NOT NULL,
    created_by VARCHAR(50),
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    modified_by VARCHAR(50),
    modified_date TIMESTAMP,
    INDEX idx_rule_set (rule_set),
    INDEX idx_enabled (enabled)
);

-- Rule evaluation results table
CREATE TABLE rule_evaluation_results (
    evaluation_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    decision_id VARCHAR(50) NOT NULL,
    rule_id VARCHAR(50) NOT NULL,
    result BOOLEAN,
    weight_contribution DECIMAL(3,2),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (decision_id) REFERENCES decisions(decision_id),
    FOREIGN KEY (rule_id) REFERENCES rules(rule_id),
    INDEX idx_decision (decision_id)
);

-- External API calls table (for monitoring and debugging)
CREATE TABLE external_api_calls (
    call_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    decision_id VARCHAR(50),
    api_name VARCHAR(100) NOT NULL,
    endpoint VARCHAR(500) NOT NULL,
    request_timestamp TIMESTAMP NOT NULL,
    response_timestamp TIMESTAMP,
    response_time_ms INT,
    http_status INT,
    success BOOLEAN,
    error_message TEXT,
    INDEX idx_decision (decision_id),
    INDEX idx_api_name (api_name)
);
```

### 5.2 Sample Data Inserts

```sql
-- Insert sample rules
INSERT INTO rules (rule_id, name, rule_set, version, enabled, weight, rule_definition)
VALUES (
  'R001',
  'License Currently Valid',
  'license_renewal',
  '1.0',
  TRUE,
  0.15,
  '{"type":"condition_check","expression":"current_license.status == '\''active'\''","weight":0.15}'
);

-- Insert sample application
INSERT INTO applications (application_id, application_type, applicant_id, submission_date, status)
VALUES (
  'APP-2026-05-12345',
  'license_renewal',
  'APP-ID-98765',
  '2026-05-27 10:30:00',
  'received'
);
```

---

## 6. CONFIGURATION FILES

### 6.1 Agent Configuration (YAML)

```yaml
agent:
  id: AGENT-RENEWAL-001
  name: "License Renewal Agent"
  description: "Autonomously processes standard license renewal applications"
  type: process_automation
  version: 1.0
  
  capabilities:
    - application_evaluation
    - auto_approval
    - document_verification
    - decision_logging
    
  settings:
    max_concurrent_applications: 100
    evaluation_timeout_seconds: 30
    confidence_threshold: 0.90
    human_review_threshold: 0.70
    
  rules:
    rule_set: "license_renewal_v1.2"
    update_frequency: hourly
    
  external_services:
    - name: police_check_service
      endpoint: "https://api.police.gov.au/background-check"
      timeout_seconds: 10
      retry_count: 3
      circuit_breaker_enabled: true
      
    - name: payment_verification
      endpoint: "https://payments.transport.nsw.gov.au/verify"
      timeout_seconds: 5
      retry_count: 2
      
  logging:
    level: INFO
    audit_all_decisions: true
    audit_external_calls: true
    
  notifications:
    enabled: true
    send_approval_email: true
    send_rejection_email: true
    channels:
      - email
      - sms (optional)
      
  monitoring:
    health_check_frequency: "*/5 * * * *"  # Every 5 minutes
    send_metrics_to: "prometheus:9090"
    alert_on_failure_rate: 0.05  # 5% failure rate
```

### 6.2 Integration Configuration

```yaml
integrations:
  databases:
    applications_db:
      type: "postgres"
      host: "db.transport.nsw.gov.au"
      port: 5432
      database: "applications"
      connection_pool_size: 20
      
    audit_db:
      type: "postgres"
      host: "audit-db.transport.nsw.gov.au"
      port: 5432
      database: "audit_logs"
      read_only: false
      
  message_queues:
    events:
      type: "azure_event_grid"
      topic: "applications-events"
      max_batch_size: 100
      
  external_apis:
    police_check:
      type: "rest"
      auth_type: "api_key"
      base_url: "https://api.police.gov.au"
      timeout: 10
      
    payment_system:
      type: "rest"
      auth_type: "oauth2"
      base_url: "https://payments.transport.nsw.gov.au"
      timeout: 5
      
  notification_services:
    email:
      provider: "sendgrid"
      api_key: "${SENDGRID_API_KEY}"
      
    sms:
      provider: "twilio"
      api_key: "${TWILIO_API_KEY}"
      
  document_storage:
    type: "azure_blob_storage"
    container: "application-documents"
```

---

## 7. MOCK DATA FOR TESTING

### 7.1 Test Case 1: Simple Approval

```json
{
  "test_id": "TEST-001",
  "description": "Standard license renewal - should auto-approve",
  "application": {
    "id": "APP-TEST-001",
    "type": "license_renewal",
    "applicant_id": "TEST-APPLICANT-001",
    "current_license": {
      "status": "active",
      "expiry_date": "2026-06-15"
    },
    "payment_info": {
      "payment_status": "completed",
      "amount_due": 125.00
    },
    "documents_verified_count": 2,
    "suspension_count_in_last_10_years": 0,
    "violation_count_180_days": 0
  },
  
  "expected_outcome": {
    "decision": "approve",
    "confidence_score": 0.95,
    "reason": "All eligibility criteria met"
  }
}
```

### 7.2 Test Case 2: Specialist Review Required

```json
{
  "test_id": "TEST-002",
  "description": "License renewal with recent violation - requires specialist review",
  "application": {
    "id": "APP-TEST-002",
    "type": "license_renewal",
    "current_license": {
      "status": "active",
      "expiry_date": "2026-06-15"
    },
    "payment_info": {
      "payment_status": "completed"
    },
    "documents_verified_count": 2,
    "violation_count_180_days": 1,
    "days_since_last_violation": 45
  },
  
  "expected_outcome": {
    "decision": "route_to_specialist",
    "confidence_score": 0.65,
    "reason": "Recent traffic violation detected - requires manual review"
  }
}
```

### 7.3 Test Case 3: Missing Documents

```json
{
  "test_id": "TEST-003",
  "description": "License renewal with missing documents",
  "application": {
    "id": "APP-TEST-003",
    "type": "license_renewal",
    "current_license": {
      "status": "active",
      "expiry_date": "2026-06-15"
    },
    "documents_verified_count": 1
  },
  
  "expected_outcome": {
    "decision": "request_information",
    "reason": "Required documents are missing"
  }
}
```

---

## 8. DEPLOYMENT CONFIGURATION

### 8.1 Docker Compose (Local Development)

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:14
    environment:
      POSTGRES_USER: dev_user
      POSTGRES_PASSWORD: dev_password
      POSTGRES_DB: applications
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init-db.sql:/docker-entrypoint-initdb.d/init.sql
      
  agent:
    build:
      context: .
      dockerfile: Dockerfile
    environment:
      DB_HOST: postgres
      DB_PORT: 5432
      DB_USER: dev_user
      DB_PASSWORD: dev_password
      LOG_LEVEL: DEBUG
      RULE_SET_VERSION: license_renewal_v1.2
    ports:
      - "8080:8080"
    depends_on:
      - postgres
    volumes:
      - ./config:/app/config
      - ./rules:/app/rules
      
  redis:
    image: redis:7
    ports:
      - "6379:6379"
      
  prometheus:
    image: prom/prometheus:latest
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - "9090:9090"

volumes:
  postgres_data:
```

### 8.2 Kubernetes Deployment (Production)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: process-automation-agent
  namespace: transport-automation
spec:
  replicas: 3
  selector:
    matchLabels:
      app: process-automation-agent
  template:
    metadata:
      labels:
        app: process-automation-agent
    spec:
      containers:
      - name: agent
        image: transport-nsw.azurecr.io/process-automation-agent:v1.0
        imagePullPolicy: Always
        ports:
        - containerPort: 8080
        env:
        - name: DB_HOST
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: host
        - name: RULE_SET_VERSION
          value: "license_renewal_v1.2"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8080
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8080
          initialDelaySeconds: 10
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: process-automation-agent-service
  namespace: transport-automation
spec:
  selector:
    app: process-automation-agent
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8080
  type: LoadBalancer
```

---

## 9. VALIDATION CHECKLIST

### Pre-Deployment Validation

- [ ] All API contracts validated against OpenAPI spec
- [ ] Database schema tested with sample data
- [ ] Rules evaluated with all test cases (100%+ coverage)
- [ ] External API integrations tested with mock/sandbox endpoints
- [ ] Audit logging verified for all decision paths
- [ ] Security: API authentication/authorization tested
- [ ] Performance: Agent processes 100+ applications/day without degradation
- [ ] Compliance: GDPR, Privacy Act requirements verified
- [ ] Error handling: All failure scenarios tested
- [ ] Documentation: API docs, rule definitions, deployment guides complete

---

## 10. NEXT DEVELOPMENT STEPS

1. **Backend Development**
   - Implement agent core using chosen framework
   - Integrate database layer
   - Implement rule evaluation engine

2. **External Integrations**
   - Develop API wrappers for police check service
   - Integrate payment verification system
   - Connect to document management system

3. **Testing**
   - Unit tests for rule engine
   - Integration tests with mock external services
   - End-to-end tests with sample data

4. **Deployment**
   - Prepare Docker images
   - Set up CI/CD pipeline
   - Configure monitoring and alerting

5. **Documentation**
   - Generate OpenAPI specs
   - Create operational runbooks
   - Prepare training materials for operations team

