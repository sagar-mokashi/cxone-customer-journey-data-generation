sample_customer_journey_data1 = {
  "customer": "James O'Connor",
  "journey_summary": "James O'Connor from a manufacturing company experiences a critical system integration failure between SAP and Salesforce, causing order synchronization issues that require immediate technical intervention and escalation.",
  "journey_events": [
    {
      "name": "Web_Session_Started",
      "platform": "Web",
      "timestamp": "2026-03-18T12:00:00Z",
      "data": {
        "visitor_id": "VISITOR-MFG-88",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "landing_page": "/support/self-service-portal",
        "device": "desktop"
      }
    },
    {
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-03-18T12:05:00Z",
      "data": {
        "visitor_id": "VISITOR-MFG-88",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "event_object": "search_bar",
        "event_action": "query",
        "metadata": { "search_term": "SAP Salesforce sync error 8000567890" }
      }
    },
    {
      "name": "Lead_Created",
      "platform": "Salesforce",
      "timestamp": "2026-03-10T08:00:00Z",
      "data": {
        "LeadId": "LD-9934",
        "Status": "New",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Lead_Converted",
      "platform": "Salesforce",
      "timestamp": "2026-03-12T11:00:00Z",
      "data": {
        "LeadId": "LD-9934",
        "ConvertedStatus": "Qualified",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Opportunity_Stage_Discovery",
      "platform": "Salesforce",
      "timestamp": "2026-03-13T09:30:00Z",
      "data": {
        "OppId": "OPP-5567",
        "Stage": "Discovery",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Opportunity_Stage_Negotiation",
      "platform": "Salesforce",
      "timestamp": "2026-03-15T14:00:00Z",
      "data": {
        "OppId": "OPP-5567",
        "Stage": "Negotiation",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Opportunity_Won",
      "platform": "Salesforce",
      "timestamp": "2026-03-18T10:00:00Z",
      "data": {
        "OppId": "OPP-5567",
        "Stage": "Closed-Won",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Order_Step_Created",
      "platform": "SAP",
      "timestamp": "2026-03-18T10:30:00Z",
      "data": {
        "VBELN": "8000567890",
        "KUNNR": "0001000013",
        "status": "In_Creation",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Order_Step_Sync_Failed",
      "platform": "SAP",
      "timestamp": "2026-03-18T10:45:00Z",
      "data": {
        "VBELN": "8000567890",
        "KUNNR": "0001000013",
        "status": "Error_Salesforce_Sync_Failed",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Order_Step_Blocked",
      "platform": "SAP",
      "timestamp": "2026-03-18T11:00:00Z",
      "data": {
        "VBELN": "8000567890",
        "KUNNR": "0001000013",
        "status": "Blocked_Integration_Error",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Interaction_Step_Inquiry",
      "platform": "CXone",
      "timestamp": "2026-03-18T13:00:00Z",
      "data": {
        "transcript_id": "TXN_INIT_5013",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customer_email": "james.oconnor@manufacturingcorp.com",
        "summary": "Customer James O'Connor initiated chat regarding critical Salesforce sync failure on SAP Order 8000567890 blocking production schedule."
      }
    },
    {
      "name": "Interaction_Step_AgentEscalation",
      "platform": "CXone",
      "timestamp": "2026-03-18T13:10:00Z",
      "data": {
        "transcript_id": "TXN_INIT_5013",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customer_email": "james.oconnor@manufacturingcorp.com",
        "summary": "Agent identified system-level integration failure and created a critical priority (P1) technical escalation ticket."
      }
    },
    {
      "name": "ServiceRequest_Created",
      "platform": "ServiceNow",
      "timestamp": "2026-03-18T13:15:00Z",
      "data": {
        "requestId": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
        "incident_number": "INC-778899",
        "status": "active",
        "urgencyScore": 10,
        "sys_id": "2b3c4d5e6f7a8901bcdef12345678901",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "ServiceRequest_Assigned",
      "platform": "ServiceNow",
      "timestamp": "2026-03-18T13:20:00Z",
      "data": {
        "requestId": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
        "incident_number": "INC-778899",
        "status": "active",
        "urgencyScore": 10,
        "assigned_to": "Integration_Engineering_Team",
        "sys_id": "2b3c4d5e6f7a8901bcdef12345678901",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-03-18T13:45:00Z",
      "data": {
        "requestId": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
        "incident_number": "INC-778899",
        "status": "active",
        "urgencyScore": 10,
        "work_note": "Identified API authentication token expiration between SAP and Salesforce middleware. Regenerating credentials.",
        "sys_id": "2b3c4d5e6f7a8901bcdef12345678901",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-03-18T14:15:00Z",
      "data": {
        "requestId": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
        "incident_number": "INC-778899",
        "status": "active",
        "urgencyScore": 10,
        "work_note": "New API credentials deployed. Testing sync for Order 8000567890. Sync successful. Releasing order block.",
        "sys_id": "2b3c4d5e6f7a8901bcdef12345678901",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Order_Step_Sync_Restored",
      "platform": "SAP",
      "timestamp": "2026-03-18T14:20:00Z",
      "data": {
        "VBELN": "8000567890",
        "KUNNR": "0001000013",
        "status": "Sync_Successful",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Order_Step_Released",
      "platform": "SAP",
      "timestamp": "2026-03-18T14:30:00Z",
      "data": {
        "VBELN": "8000567890",
        "KUNNR": "0001000013",
        "status": "Released_For_Delivery",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "ServiceRequest_Resolved",
      "platform": "ServiceNow",
      "timestamp": "2026-03-18T14:45:00Z",
      "data": {
        "requestId": "b2c3d4e5-f6a7-8901-bcde-f12345678901",
        "incident_number": "INC-778899",
        "status": "completed",
        "urgencyScore": 10,
        "resolution_code": "Integration_Credentials_Renewed",
        "sys_id": "2b3c4d5e6f7a8901bcdef12345678901",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    },
    {
      "name": "Interaction_Step_Resolution",
      "platform": "CXone",
      "timestamp": "2026-03-18T15:00:00Z",
      "data": {
        "transcript_id": "TXN_INIT_5013",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customer_email": "james.oconnor@manufacturingcorp.com",
        "summary": "Agent confirmed successful order sync and release; customer confirmed production is resumed and issue resolved."
      }
    },
    {
      "name": "Opportunity_Updated",
      "platform": "Salesforce",
      "timestamp": "2026-03-18T15:00:00Z",
      "data": {
        "OppId": "OPP-5567",
        "Stage": "Closed-Won",
        "notes": "Integration issue resolved. Order successfully synced and released.",
        "customer_id": "CUST0014",
        "contact_id": "50000013",
        "customerEmail": "james.oconnor@manufacturingcorp.com"
      }
    }
  ]
}