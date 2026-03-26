sample_customer_journey_data1 = {
  "customer": "David Okafor",
  "journey_summary": "David Okafor from a logistics company requests an urgent subscription upgrade... requiring investigation across SAP provisioning, Salesforce account status, and ServiceNow technical configuration.",
  "journey_events": [
    {
      "name": "Web_Session_Started",
      "platform": "Web",
      "timestamp": "2026-04-15T13:00:00Z",
      "data": {
        "visitor_id": "VISITOR-LOG-455",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "landing_page": "/products/api-documentation",
        "device": "tablet"
      }
    },
    {
      "name": "Page_View",
      "platform": "Web",
      "timestamp": "2026-04-15T13:10:00Z",
      "data": {
        "visitor_id": "VISITOR-LOG-455",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "page_url": "/pricing/premium-tier",
        "device": "tablet"
      }
    },
    {
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-15T13:15:00Z",
      "data": {
        "visitor_id": "VISITOR-LOG-455",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "event_object": "upgrade_cta",
        "event_action": "click",
        "metadata": {
          "target_tier": "premium",
          "current_tier": "standard"
        }
      }
    },
    {
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-15T13:18:00Z",
      "data": {
        "visitor_id": "VISITOR-LOG-455",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "event_object": "contact_sales_form",
        "event_action": "submit",
        "metadata": {
          "urgency": "immediate",
          "request_type": "upgrade"
        }
      }
    },
    {
      "name": "Lead_Created",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T13:20:00Z",
      "data": {
        "LeadId": "LD-4455",
        "Status": "New",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Lead_Converted",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T13:45:00Z",
      "data": {
        "LeadId": "LD-4455",
        "ConvertedStatus": "Qualified",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Opportunity_Stage_Discovery",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T14:00:00Z",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Discovery",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Opportunity_Stage_Negotiation",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T15:30:00Z",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Negotiation",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Opportunity_Won",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T16:00:00Z",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Closed-Won",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Order_Step_Created",
      "platform": "SAP",
      "timestamp": "2026-04-15T16:15:00Z",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "status": "In_Creation",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Order_Step_Pending_Approval",
      "platform": "SAP",
      "timestamp": "2026-04-15T16:30:00Z",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "status": "Pending_Contract_Approval",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Order_Step_Approved",
      "platform": "SAP",
      "timestamp": "2026-04-16T09:00:00Z",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "status": "Approved_For_Provisioning",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Order_Step_Provisioning_Delayed",
      "platform": "SAP",
      "timestamp": "2026-04-16T10:00:00Z",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "status": "Provisioning_Delayed_API_Config_Required",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Interaction_Step_Inquiry",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:00:00Z",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "summary": "Customer David Okafor initiated chat requesting status update on premium tier upgrade..."
      }
    },
    {
      "name": "Parallel_CRM_Account_Audit",
      "platform": "Salesforce",
      "timestamp": "2026-04-16T11:05:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "OppId": "OPP-9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng",
        "status": "Account_Entitlements_Review_Triggered"
      }
    },
    {
      "name": "MidOffice_Technical_Search",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:10:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "worker_action": "Search_API_Provisioning_Guides_Premium"
      }
    },
    {
      "name": "Interaction_Step_AgentEscalation",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:15:00Z",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "summary": "Agent identified that premium tier upgrade requires manual API configuration..."
      }
    },
    {
      "name": "ServiceRequest_Created",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T11:20:00Z",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "incident_number": "INC-998800",
        "status": "New",
        "urgencyScore": 8,
        "sys_id": "4d5e6f7a8b9c0123def0234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "BackOffice_Ticket_Routing",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T11:22:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng",
        "action": "Routing_to_API_DevOps_Team"
      }
    },
    {
      "name": "ServiceRequest_Assigned",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T11:25:00Z",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "incident_number": "INC-998800",
        "status": "Assigned",
        "urgencyScore": 8,
        "assigned_to": "API_Provisioning_Team",
        "sys_id": "4d5e6f7a8b9c0123def0234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "MidOffice_Entitlement_Verification",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:45:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "action": "Verified_Premium_Contract_Active"
      }
    },
    {
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T12:00:00Z",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "incident_number": "INC-998800",
        "status": "Work_in_Progress",
        "urgencyScore": 8,
        "work_note": "Configuring premium tier API access for customer CUST0020...",
        "sys_id": "4d5e6f7a8b9c0123def0234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Parallel_SAP_Environment_Prep",
      "platform": "SAP",
      "timestamp": "2026-04-16T12:15:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng",
        "status": "Preparing_API_Sandbox_Environment"
      }
    },
    {
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T12:45:00Z",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "incident_number": "INC-998800",
        "status": "Work_in_Progress",
        "urgencyScore": 8,
        "work_note": "API configuration completed. Generated new API keys...",
        "sys_id": "4d5e6f7a8b9c0123def0234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Order_Step_Provisioning_Complete",
      "platform": "SAP",
      "timestamp": "2026-04-16T13:00:00Z",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "status": "Provisioning_Complete",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Order_Step_Active",
      "platform": "SAP",
      "timestamp": "2026-04-16T13:15:00Z",
      "data": {
        "VBELN": "8000998877",
        "KUNNR": "0001000019",
        "status": "Service_Active",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "ServiceRequest_Resolved",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T13:30:00Z",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "incident_number": "INC-998800",
        "status": "Resolved",
        "urgencyScore": 8,
        "resolution_code": "Premium_Tier_API_Configured_Successfully",
        "sys_id": "4d5e6f7a8b9c0123def0234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "name": "Contact_Step_Disposition",
      "platform": "CXone",
      "timestamp": "2026-04-16T13:50:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "disposition_code": "Provisioning_Success_API_Enabled"
      }
    },
    {
      "name": "Contact_Step_ACW",
      "platform": "CXone",
      "timestamp": "2026-04-16T13:55:00Z",
      "dataset_phase": "Phase_4",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "acw_duration": "120s"
      }
    },
    {
      "name": "Interaction_Step_Resolution",
      "platform": "CXone",
      "timestamp": "2026-04-16T14:00:00Z",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "summary": "Agent confirmed premium tier upgrade is complete with API access enabled..."
      }
    },
    {
      "name": "Opportunity_Updated",
      "platform": "Salesforce",
      "timestamp": "2026-04-16T14:05:00Z",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Closed-Won",
        "notes": "Premium tier upgrade completed successfully. API configuration...",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    }
  ]
}