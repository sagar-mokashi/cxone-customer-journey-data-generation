sample_customer_journey_data2 = {
  "customer": "Sam Taylor",
  "journey_summary": "Phase 3: Comprehensive granular journey starting with anonymous web research, leading to a Salesforce tier upgrade, SAP provisioning error, and a ServiceNow technical configuration lifecycle.",
  "journey_events": [
    {
      "name": "Web_Session_Started",
      "platform": "Web",
      "timestamp": "2026-03-04T07:15:00Z",
      "data": {
        "visitor_id": "VISITOR-ENT-707",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "landing_page": "/pricing/enterprise-upgrade",
        "device": "mobile"
      }
    },
    {
      "name": "Tag_Manager_Event",
      "platform": "GTM",
      "timestamp": "2026-03-04T07:20:00Z",
      "data": {
        "visitor_id": "VISITOR-ENT-707",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "event_object": "compare_table",
        "event_action": "click",
        "metadata": { "feature": "SAP_Integration_Provisioning" }
      }
    },
    {
      "name": "Lead_Converted",
      "platform": "Salesforce",
      "timestamp": "2026-03-04T08:00:00Z",
      "data": {
        "LeadId": "LD-5544",
        "ConvertedStatus": "Qualified",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "Opportunity_Stage_Negotiation",
      "platform": "Salesforce",
      "timestamp": "2026-03-04T09:30:00Z",
      "data": {
        "OppId": "OPP-001",
        "Stage": "Negotiation",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "Opportunity_Won",
      "platform": "Salesforce",
      "timestamp": "2026-03-04T10:00:00Z",
      "data": {
        "OppId": "OPP-001",
        "Stage": "Closed-Won",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "Order_Step_Created",
      "platform": "SAP",
      "timestamp": "2026-03-04T10:15:00Z",
      "data": {
        "VBELN": "9000551",
        "status": "In_Creation",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "Order_Step_Provisioning_Failed",
      "platform": "SAP",
      "timestamp": "2026-03-04T10:45:00Z",
      "data": {
        "VBELN": "9000551",
        "status": "Error_Service_Not_Active",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "Interaction_Step_Inquiry",
      "platform": "CXone",
      "timestamp": "2026-03-04T11:00:00Z",
      "data": {
        "transcript_id": "TXN_SAM_101",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customer_email": "s.taylor@enterprise.io",
        "summary": "Customer Sam Taylor initiated chat regarding Enterprise tier upgrade in Salesforce and subsequent SAP provisioning error on Order 9000551."
      }
    },
    {
      "name": "ServiceRequest_Created",
      "platform": "ServiceNow",
      "timestamp": "2026-03-04T11:15:00Z",
      "data": {
        "incident_number": "INC-445566",
        "status": "New",
        "urgencyScore": 8,
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "ServiceRequest_Assigned",
      "platform": "ServiceNow",
      "timestamp": "2026-03-04T11:20:00Z",
      "data": {
        "incident_number": "INC-445566",
        "status": "Assigned",
        "urgencyScore": 8,
        "assigned_to": "Cloud_Ops_Team",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "ServiceRequest_WorkNote",
      "platform": "ServiceNow",
      "timestamp": "2026-03-04T11:45:00Z",
      "data": {
        "incident_number": "INC-445566",
        "status": "Work_in_Progress",
        "urgencyScore": 8,
        "work_note": "Manually triggering SAP provisioning sync for OPP-001. Service is now active.",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "ServiceRequest_Resolved",
      "platform": "ServiceNow",
      "timestamp": "2026-03-04T12:00:00Z",
      "data": {
        "incident_number": "INC-445566",
        "status": "Resolved",
        "urgencyScore": 8,
        "resolution_code": "Manual_Sync_Success",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customerEmail": "s.taylor@enterprise.io"
      }
    },
    {
      "name": "Interaction_Step_Resolution",
      "platform": "CXone",
      "timestamp": "2026-03-04T12:10:00Z",
      "data": {
        "transcript_id": "TXN_SAM_101",
        "customer_id": "CUST-707",
        "contact_id": "CNT-889900",
        "customer_email": "s.taylor@enterprise.io",
        "summary": "Agent confirmed SAP provisioning sync is successful and service is now active; Sam confirmed access."
      }
    }
  ]
}