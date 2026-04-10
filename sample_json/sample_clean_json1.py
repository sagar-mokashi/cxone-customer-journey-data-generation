sample_clean_customer_journey_data1 = {
  "customer": "David Okafor",
  "journey_summary": "David Okafor from a logistics company requests an urgent subscription upgrade... requiring investigation across SAP provisioning, Salesforce account status, and ServiceNow technical configuration.",
  "journey_events": [
    {
      "event_id": "EVT-001",
      "name": "Web_Session_Started",
      "platform": "Web",
      "timestamp": "2026-04-15T13:00:00Z",
      "description": "David starts a web session focused on researching a premium upgrade.",
      "data": {
        "visitor_id": "VISITOR-LOG-455",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "landing_page": "/products/api-documentation",
        "device": "tablet"
      }
    },
    {
      "event_id": "EVT-002",
      "name": "Page_View",
      "platform": "Web",
      "timestamp": "2026-04-15T13:10:00Z",
      "description": "The customer views the premium-tier pricing page.",
      "data": {
        "visitor_id": "VISITOR-LOG-455",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "page_url": "/pricing/premium-tier",
        "device": "tablet"
      }
    },
    {
      "event_id": "EVT-003",
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-15T13:15:00Z",
      "description": "The user clicks the upgrade call-to-action.",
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
      "event_id": "EVT-004",
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-04-15T13:18:00Z",
      "description": "The contact sales form is submitted for an upgrade request.",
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
      "event_id": "EVT-005",
      "name": "Lead_Created",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T13:20:00Z",
      "description": "A new lead is created in Salesforce.",
      "data": {
        "LeadId": "LD-4455",
        "Status": "New",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "event_id": "EVT-006",
      "name": "Lead_Converted",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T13:45:00Z",
      "description": "The lead is converted to a qualified sales record.",
      "data": {
        "LeadId": "LD-4455",
        "ConvertedStatus": "Qualified",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "event_id": "EVT-007",
      "name": "Opportunity_Stage_Discovery",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T14:00:00Z",
      "description": "The opportunity enters the discovery stage.",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Discovery",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "event_id": "EVT-008",
      "name": "Opportunity_Stage_Negotiation",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T15:30:00Z",
      "description": "Commercial terms move into negotiation.",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Negotiation",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "event_id": "EVT-009",
      "name": "Opportunity_Won",
      "platform": "Salesforce",
      "timestamp": "2026-04-15T16:00:00Z",
      "description": "The upgrade opportunity is marked closed-won.",
      "data": {
        "OppId": "OPP-9988",
        "Stage": "Closed-Won",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng"
      }
    },
    {
      "event_id": "EVT-010",
      "name": "Order_Step_Created",
      "platform": "SAP",
      "timestamp": "2026-04-15T16:15:00Z",
      "description": "SAP creates the order for the premium upgrade.",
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
      "event_id": "EVT-011",
      "name": "Order_Step_Pending_Approval",
      "platform": "SAP",
      "timestamp": "2026-04-15T16:30:00Z",
      "description": "The order awaits contract approval in SAP.",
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
      "event_id": "EVT-012",
      "name": "Order_Step_Approved",
      "platform": "SAP",
      "timestamp": "2026-04-16T09:00:00Z",
      "description": "The order is approved for provisioning.",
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
      "event_id": "EVT-013",
      "name": "Order_Step_Provisioning_Delayed",
      "platform": "SAP",
      "timestamp": "2026-04-16T10:00:00Z",
      "description": "Provisioning is delayed pending API configuration.",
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
      "event_id": "EVT-014",
      "name": "Interaction_Step_Inquiry",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:00:00Z",
      "description": "David opens a CXone interaction to check the upgrade status.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "summary": "Customer David Okafor initiated chat requesting status update on premium tier upgrade..."
      }
    },
    {
      "event_id": "EVT-015",
      "name": "Parallel_CRM_Account_Audit",
      "platform": "Salesforce",
      "timestamp": "2026-04-16T11:05:00Z",
      "dataset_phase": "Phase_4",
      "description": "Salesforce runs an account entitlement review in parallel.",
      "data": {
        "OppId": "OPP-9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng",
        "status": "Account_Entitlements_Review_Triggered"
      }
    },
    {
      "event_id": "EVT-016",
      "name": "MidOffice_Technical_Search",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:10:00Z",
      "dataset_phase": "Phase_4",
      "description": "The agent searches internal guidance for premium API provisioning.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "worker_action": "Search_API_Provisioning_Guides_Premium"
      }
    },
    {
      "event_id": "EVT-017",
      "name": "Interaction_Step_AgentEscalation",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:15:00Z",
      "description": "The agent escalates the case for manual API configuration.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "summary": "Agent identified that premium tier upgrade requires manual API configuration..."
      }
    },
    {
      "event_id": "EVT-018",
      "name": "ServiceRequest_Created",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T11:20:00Z",
      "description": "A ServiceNow request is created for API provisioning support.",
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
      "event_id": "EVT-019",
      "name": "BackOffice_Ticket_Routing",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T11:22:00Z",
      "dataset_phase": "Phase_4",
      "description": "The ticket is routed to the API DevOps team.",
      "data": {
        "requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customerEmail": "d.okafor@globallogistics.ng",
        "action": "Routing_to_API_DevOps_Team"
      }
    },
    {
      "event_id": "EVT-020",
      "name": "ServiceRequest_Assigned",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T11:25:00Z",
      "description": "The ServiceNow request is assigned to the provisioning team.",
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
      "event_id": "EVT-021",
      "name": "MidOffice_Entitlement_Verification",
      "platform": "CXone",
      "timestamp": "2026-04-16T11:45:00Z",
      "dataset_phase": "Phase_4",
      "description": "The agent verifies that the premium contract is active.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "action": "Verified_Premium_Contract_Active"
      }
    },
    {
      "event_id": "EVT-022",
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T12:00:00Z",
      "description": "A work note records active API access configuration work.",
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
      "event_id": "EVT-023",
      "name": "Parallel_SAP_Environment_Prep",
      "platform": "SAP",
      "timestamp": "2026-04-16T12:15:00Z",
      "dataset_phase": "Phase_4",
      "description": "SAP prepares the sandbox environment for API enablement.",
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
      "event_id": "EVT-024",
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T12:45:00Z",
      "description": "A work note confirms API configuration progress and key generation.",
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
      "event_id": "EVT-025",
      "name": "Order_Step_Provisioning_Complete",
      "platform": "SAP",
      "timestamp": "2026-04-16T13:00:00Z",
      "description": "Provisioning is completed in SAP.",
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
      "event_id": "EVT-026",
      "name": "Order_Step_Active",
      "platform": "SAP",
      "timestamp": "2026-04-16T13:15:00Z",
      "description": "The upgraded service is now active.",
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
      "event_id": "EVT-027",
      "name": "ServiceRequest_Resolved",
      "platform": "ServiceNow",
      "timestamp": "2026-04-16T13:30:00Z",
      "description": "The ServiceNow request is resolved after successful API configuration.",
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
      "event_id": "EVT-028",
      "name": "Contact_Step_Disposition",
      "platform": "CXone",
      "timestamp": "2026-04-16T13:50:00Z",
      "dataset_phase": "Phase_4",
      "description": "The CXone contact is dispositioned as a provisioning success.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "disposition_code": "Provisioning_Success_API_Enabled"
      }
    },
    {
      "event_id": "EVT-029",
      "name": "Contact_Step_ACW",
      "platform": "CXone",
      "timestamp": "2026-04-16T13:55:00Z",
      "dataset_phase": "Phase_4",
      "description": "The agent completes after-call work for the upgrade interaction.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "acw_duration": "120s"
      }
    },
    {
      "event_id": "EVT-030",
      "name": "Interaction_Step_Resolution",
      "platform": "CXone",
      "timestamp": "2026-04-16T14:00:00Z",
      "description": "The agent confirms that the premium upgrade is complete.",
      "data": {
        "transcript_id": "TXN_INIT_9988",
        "customer_id": "CUST0020",
        "contact_id": "50000019",
        "customer_email": "d.okafor@globallogistics.ng",
        "summary": "Agent confirmed premium tier upgrade is complete with API access enabled..."
      }
    },
    {
      "event_id": "EVT-031",
      "name": "Opportunity_Updated",
      "platform": "Salesforce",
      "timestamp": "2026-04-16T14:05:00Z",
      "description": "Salesforce records the final successful upgrade update.",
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