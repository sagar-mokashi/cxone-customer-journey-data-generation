sample_customer_journey_data2 = {
  "customer": "Maria Chen",
  "journey_summary": "Maria Chen from a healthcare technology company experiences a critical billing dispute... requiring investigation across SAP billing records, Salesforce account review, and ServiceNow dispute resolution.",
  "journey_events": [
    {
      "name": "Web_Session_Started",
      "platform": "Web",
      "timestamp": "2026-04-10T08:30:00Z",
      "data": {
        "visitor_id": "VISITOR-HEALTH-201",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "landing_page": "/billing/invoice-history",
        "device": "desktop"
      }
    },
    {
      "name": "Page_View",
      "platform": "Web",
      "timestamp": "2026-04-10T08:35:00Z",
      "data": {
        "visitor_id": "VISITOR-HEALTH-201",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "page_url": "/billing/invoice-detail/INV-2024-8876",
        "device": "desktop"
      }
    },
    {
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-10T08:40:00Z",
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
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-10T08:45:00Z",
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
      "name": "Lead_Created",
      "platform": "Salesforce",
      "timestamp": "2026-03-15T10:00:00Z",
      "data": {
        "LeadId": "LD-8821",
        "Status": "New",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "name": "Lead_Converted",
      "platform": "Salesforce",
      "timestamp": "2026-03-18T14:30:00Z",
      "data": {
        "LeadId": "LD-8821",
        "ConvertedStatus": "Qualified",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "name": "Opportunity_Stage_Discovery",
      "platform": "Salesforce",
      "timestamp": "2026-03-20T09:00:00Z",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Discovery",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "name": "Opportunity_Stage_Negotiation",
      "platform": "Salesforce",
      "timestamp": "2026-03-25T11:00:00Z",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Negotiation",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "name": "Opportunity_Won",
      "platform": "Salesforce",
      "timestamp": "2026-04-01T15:00:00Z",
      "data": {
        "OppId": "OPP-7734",
        "Stage": "Closed-Won",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com"
      }
    },
    {
      "name": "Order_Step_Created",
      "platform": "SAP",
      "timestamp": "2026-04-02T09:00:00Z",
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
      "name": "Order_Step_Released",
      "platform": "SAP",
      "timestamp": "2026-04-02T10:30:00Z",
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
      "name": "Order_Step_Billing_Error",
      "platform": "SAP",
      "timestamp": "2026-04-05T08:00:00Z",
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
      "name": "Order_Step_Invoice_Generated",
      "platform": "SAP",
      "timestamp": "2026-04-05T09:00:00Z",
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
      "name": "Interaction_Step_Inquiry",
      "platform": "CXone",
      "timestamp": "2026-04-10T09:00:00Z",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "summary": "Customer Maria Chen initiated chat regarding Invoice INV-2024-8876 showing unexpected charges..."
      }
    },
    {
      "name": "Parallel_CRM_Ticket_Sync",
      "platform": "Salesforce",
      "timestamp": "2026-04-10T09:02:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "OppId": "OPP-7734",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com",
        "notes": "Parallel Event: Salesforce Case auto-updated with CXone chat status."
      }
    },
    {
      "name": "Parallel_SAP_Account_Check",
      "platform": "SAP",
      "timestamp": "2026-04-10T09:05:00Z",
      "dataset_phase": "Phase_4",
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
      "name": "MidOffice_Knowledge_Retrieval",
      "platform": "CXone",
      "timestamp": "2026-04-10T09:10:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "worker_action": "Retrieved KB-Healthcare-Dispute-Protocols"
      }
    },
    {
      "name": "Interaction_Step_AgentEscalation",
      "platform": "CXone",
      "timestamp": "2026-04-10T09:15:00Z",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "summary": "Agent reviewed SAP Order 8000445566 and confirmed billing discrepancy..."
      }
    },
    {
      "name": "ServiceRequest_Created",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T09:20:00Z",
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
      "name": "BackOffice_Escalation_Routing",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T09:22:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "requestId": "a1b2c3d4-e5f6-7890-abcd-123456789012",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customerEmail": "maria.chen@healthtechsolutions.com",
        "action": "Routing_to_Finance_L2_Review"
      }
    },
    {
      "name": "ServiceRequest_Assigned",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T09:25:00Z",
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
      "name": "MidOffice_Supervisor_Review",
      "platform": "CXone",
      "timestamp": "2026-04-10T10:00:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "action": "Supervisor_Validated_Duplicate_Charge"
      }
    },
    {
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T10:30:00Z",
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
      "name": "BackOffice_Fulfillment_Approval",
      "platform": "SAP",
      "timestamp": "2026-04-10T10:45:00Z",
      "dataset_phase": "Phase_4",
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
      "name": "Order_Step_Credit_Memo_Created",
      "platform": "SAP",
      "timestamp": "2026-04-10T11:00:00Z",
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
      "name": "Order_Step_Credit_Memo_Approved",
      "platform": "SAP",
      "timestamp": "2026-04-10T13:00:00Z",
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
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T13:15:00Z",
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
      "name": "ServiceRequest_Resolved",
      "platform": "ServiceNow",
      "timestamp": "2026-04-10T13:30:00Z",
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
      "name": "Contact_Step_Disposition",
      "platform": "CXone",
      "timestamp": "2026-04-10T13:40:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "disposition": "Issue_Resolved_Credit_Issued"
      }
    },
    {
      "name": "Contact_Step_ACW",
      "platform": "CXone",
      "timestamp": "2026-04-10T13:42:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "acw_time": "180s"
      }
    },
    {
      "name": "Interaction_Step_Resolution",
      "platform": "CXone",
      "timestamp": "2026-04-10T13:45:00Z",
      "data": {
        "transcript_id": "TXN_MARIA_5009",
        "customer_id": "CUST0010",
        "contact_id": "50000009",
        "customer_email": "maria.chen@healthtechsolutions.com",
        "summary": "Agent confirmed credit memo approved and refund processing initiated..."
      }
    },
    {
      "name": "Opportunity_Updated",
      "platform": "Salesforce",
      "timestamp": "2026-04-10T14:00:00Z",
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