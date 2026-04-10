sample_clean_customer_journey_data2 = {
  "customer": "Maria Chen",
  "journey_summary": "Maria Chen from a healthcare technology company experiences a critical billing dispute... requiring investigation across SAP billing records, Salesforce account review, and ServiceNow dispute resolution.",
  "journey_events": [
    {
      "event_id": "EVT-M-001",
      "name": "Web_Session_Started",
      "platform": "Web",
      "timestamp": "2026-04-10T08:30:00Z",
      "description": "Maria starts a billing-related web session.",
      "data": {
        "visitor_id": "VISITOR-HEALTH-201",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "landing_page": "/billing/invoice-history",
        "device": "desktop"
      }
    },
    {
      "event_id": "EVT-M-002",
      "name": "Page_View",
      "platform": "Web",
      "timestamp": "2026-04-10T08:35:00Z",
      "description": "The customer reviews the detailed invoice page for the disputed bill.",
      "data": {
        "visitor_id": "VISITOR-HEALTH-201",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "page_url": "/billing/invoice-detail/INV-2024-8876",
        "device": "desktop"
      }
    },
    {
      "event_id": "EVT-M-003",
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-10T08:40:00Z",
      "description": "Maria clicks to download the invoice PDF for review.",
      "data": {
        "visitor_id": "VISITOR-HEALTH-201",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "event_object": "download_button",
        "event_action": "click",
        "metadata": {
          "document_type": "invoice_pdf",
          "invoice_number": "INV-2024-8876"
        }
      }
    },
    {
      "event_id": "EVT-M-004",
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-10T08:45:00Z",
      "description": "The customer initiates a billing dispute from the invoice screen.",
      "data": {
        "visitor_id": "VISITOR-HEALTH-201",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "event_object": "dispute_button",
        "event_action": "click",
        "metadata": {
          "invoice_number": "INV-2024-8876",
          "disputed_amount": "12500.00"
        }
      }
    },
    {
      "event_id": "EVT-M-005",
      "name": "Lead_Created",
      "platform": "Salesforce",
      "timestamp": "2026-03-15T10:00:00Z",
      "description": "A Salesforce lead is created earlier in the customer lifecycle.",
      "data": {
        "LeadId": "LD-8821",
        "Status": "New",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-006",
      "name": "Lead_Converted",
      "platform": "Salesforce",
      "timestamp": "2026-03-18T14:30:00Z",
      "description": "The original lead is converted to a qualified opportunity path.",
      "data": {
        "LeadId": "LD-8821",
        "ConvertedStatus": "Qualified",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-007",
      "name": "Opportunity_Stage_Discovery",
      "platform": "Salesforce",
      "timestamp": "2026-03-20T09:00:00Z",
      "description": "The sales opportunity enters the discovery stage.",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Discovery",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-008",
      "name": "Opportunity_Stage_Negotiation",
      "platform": "Salesforce",
      "timestamp": "2026-03-25T11:00:00Z",
      "description": "Commercial terms move into negotiation in Salesforce.",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Negotiation",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-009",
      "name": "Opportunity_Won",
      "platform": "Salesforce",
      "timestamp": "2026-04-01T15:00:00Z",
      "description": "The opportunity is marked closed-won before the billing issue emerges.",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Closed-Won",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-010",
      "name": "Order_Step_Created",
      "platform": "SAP",
      "timestamp": "2026-04-02T09:00:00Z",
      "description": "SAP creates the commercial order tied to the customer account.",
      "data": {
        "VBELN": "8000445566",
        "KUNNR": "0001000009",
        "status": "In_Creation",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-011",
      "name": "Order_Step_Released",
      "platform": "SAP",
      "timestamp": "2026-04-02T10:30:00Z",
      "description": "The order is released forward into the billing flow.",
      "data": {
        "VBELN": "8000445566",
        "KUNNR": "0001000009",
        "status": "Released_For_Billing",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-012",
      "name": "Order_Step_Billing_Error",
      "platform": "SAP",
      "timestamp": "2026-04-05T08:00:00Z",
      "description": "SAP detects a billing error caused by duplicate invoice items.",
      "data": {
        "VBELN": "8000445566",
        "KUNNR": "0001000009",
        "status": "Billing_Error_Duplicate_Items",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-013",
      "name": "Order_Step_Invoice_Generated",
      "platform": "SAP",
      "timestamp": "2026-04-05T09:00:00Z",
      "description": "An invoice is generated while the billing record still carries errors.",
      "data": {
        "VBELN": "8000445566",
        "KUNNR": "0001000009",
        "status": "Invoice_Generated_With_Errors",
        "invoice_number": "INV-2024-8876",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-014",
      "name": "Interaction_Step_Inquiry",
      "platform": "CXone",
      "timestamp": "2026-04-10T09:00:00Z",
      "description": "Maria opens a CXone interaction to dispute the invoice charge.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "summary": "Customer Maria Chen initiated chat regarding Invoice INV-2024-8876 showing unexpected charges..."
      }
    },
    {
      "event_id": "EVT-M-015",
      "name": "Parallel_CRM_Ticket_Sync",
      "platform": "Salesforce",
      "timestamp": "2026-04-10T09:02:00Z",
      "dataset_phase": "Phase_4",
      "description": "Salesforce is updated in parallel with the live support interaction.",
      "data": {
        "OppId": "OPP-7734",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com",
        "notes": "Parallel Event: Salesforce Case auto-updated with CXone chat status."
      }
    },
    {
      "event_id": "EVT-M-016",
      "name": "Parallel_SAP_Account_Check",
      "platform": "SAP",
      "timestamp": "2026-04-10T09:05:00Z",
      "dataset_phase": "Phase_4",
      "description": "A live SAP account verification runs while the dispute is being handled.",
      "data": {
        "VBELN": "8000445566",
        "KUNNR": "0001000009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com",
        "status": "Live_Account_Verification_In_Progress"
      }
    },
    {
      "event_id": "EVT-M-017",
      "name": "MidOffice_Knowledge_Retrieval",
      "platform": "CXone",
      "timestamp": "2026-04-10T09:10:00Z",
      "dataset_phase": "Phase_4",
      "description": "The agent retrieves billing dispute guidance from the knowledge base.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "worker_action": "Retrieved KB-Healthcare-Dispute-Protocols"
      }
    },
    {
      "event_id": "EVT-M-018",
      "name": "Interaction_Step_AgentEscalation",
      "platform": "CXone",
      "timestamp": "2026-04-10T09:15:00Z",
      "description": "The agent confirms the discrepancy and escalates the case.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "summary": "Agent reviewed SAP Order 8000445566 and confirmed billing discrepancy..."
      }
    },
    {
      "event_id": "EVT-M-019",
      "name": "ServiceRequest_Created",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T09:20:00Z",
      "description": "A ServiceNow request is created to handle the billing dispute.",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "incident_number": "INC-990011",
        "status": "active",
        "urgencyScore": 8,
        "sys_id": "a1b2c3d4e5f67890abcd123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-020",
      "name": "BackOffice_Escalation_Routing",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T09:22:00Z",
      "dataset_phase": "Phase_4",
      "description": "The case is routed to the finance L2 back-office review queue.",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com",
        "action": "Routing_to_Finance_L2_Review"
      }
    },
    {
      "event_id": "EVT-M-021",
      "name": "ServiceRequest_Assigned",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T09:25:00Z",
      "description": "Ownership of the dispute is assigned to the billing team.",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "incident_number": "INC-990011",
        "status": "active",
        "urgencyScore": 8,
        "assigned_to": "Billing_Dispute_Team",
        "sys_id": "a1b2c3d4e5f67890abcd123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-022",
      "name": "MidOffice_Supervisor_Review",
      "platform": "CXone",
      "timestamp": "2026-04-10T10:00:00Z",
      "dataset_phase": "Phase_4",
      "description": "A supervisor validates that the disputed charge is duplicated.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "action": "Supervisor_Validated_Duplicate_Charge"
      }
    },
    {
      "event_id": "EVT-M-023",
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T10:30:00Z",
      "description": "A work note records the confirmed duplicate line-item amount.",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "incident_number": "INC-990011",
        "status": "pending",
        "urgencyScore": 8,
        "work_note": "Reviewed SAP billing records. Confirmed duplicate line items totaling $12,500...",
        "sys_id": "a1b2c3d4e5f67890abcd123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-024",
      "name": "BackOffice_Fulfillment_Approval",
      "platform": "SAP",
      "timestamp": "2026-04-10T10:45:00Z",
      "dataset_phase": "Phase_4",
      "description": "SAP approves the internal workflow to issue a credit memo.",
      "data": {
        "VBELN": "8000445567",
        "KUNNR": "0001000009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com",
        "status": "Credit_Memo_Workflow_Approved"
      }
    },
    {
      "event_id": "EVT-M-025",
      "name": "Order_Step_Credit_Memo_Created",
      "platform": "SAP",
      "timestamp": "2026-04-10T11:00:00Z",
      "description": "A credit memo order is created for the disputed amount.",
      "data": {
        "VBELN": "8000445567",
        "KUNNR": "0001000009",
        "status": "Credit_Memo_Processing",
        "reference_invoice": "INV-2024-8876",
        "credit_amount": "12500.00",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-026",
      "name": "Order_Step_Credit_Memo_Approved",
      "platform": "SAP",
      "timestamp": "2026-04-10T13:00:00Z",
      "description": "The credit memo is approved in SAP.",
      "data": {
        "VBELN": "8000445567",
        "KUNNR": "0001000009",
        "status": "Credit_Memo_Approved",
        "reference_invoice": "INV-2024-8876",
        "credit_amount": "12500.00",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-027",
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T13:15:00Z",
      "description": "A work note confirms the approved credit memo and customer notification step.",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "incident_number": "INC-990011",
        "status": "pending",
        "urgencyScore": 8,
        "work_note": "Credit memo approved in SAP. Customer will receive corrected invoice within 24 hours...",
        "sys_id": "a1b2c3d4e5f67890abcd123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-028",
      "name": "ServiceRequest_Resolved",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T13:30:00Z",
      "description": "The incident is resolved after the billing correction is completed.",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "incident_number": "INC-990011",
        "status": "completed",
        "urgencyScore": 8,
        "resolution_code": "Billing_Error_Corrected_Credit_Issued",
        "sys_id": "a1b2c3d4e5f67890abcd123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "event_id": "EVT-M-029",
      "name": "Contact_Step_Disposition",
      "platform": "CXone",
      "timestamp": "2026-04-10T13:40:00Z",
      "dataset_phase": "Phase_4",
      "description": "The contact is dispositioned as resolved in CXone.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "disposition": "Issue_Resolved_Credit_Issued"
      }
    },
    {
      "event_id": "EVT-M-030",
      "name": "Contact_Step_ACW",
      "platform": "CXone",
      "timestamp": "2026-04-10T13:42:00Z",
      "dataset_phase": "Phase_4",
      "description": "The agent completes after-call work for the billing dispute interaction.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "acw_time": "180s"
      }
    },
    {
      "event_id": "EVT-M-031",
      "name": "Interaction_Step_Resolution",
      "platform": "CXone",
      "timestamp": "2026-04-10T13:45:00Z",
      "description": "The customer is informed that refund processing has started.",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "summary": "Agent confirmed credit memo approved and refund processing initiated..."
      }
    },
    {
      "event_id": "EVT-M-032",
      "name": "Opportunity_Updated",
      "platform": "Salesforce",
      "timestamp": "2026-04-10T14:00:00Z",
      "description": "Salesforce records a final opportunity update after resolution.",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Closed-Won",
        "notes": "Billing dispute resolved. Credit memo issued for $12,500...",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    }
  ]
}