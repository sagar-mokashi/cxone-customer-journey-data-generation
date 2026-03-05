sample_customer_journey_data1 = {
    "customer": "Riley Quinn",
    "journey_events": [
      {
        "name": "Opportunity",
        "platform": "Salesforce",
        "timestamp": "2026-03-03T08:00:00Z",
        "data": {
          "OppId": "OPP-772211",
          "Stage": "Closed-Won",
          "customer_id": "CUST-8844",
          "contact_id": "CON-1122",
          "customerEmail": "riley.q@enterprise.com"
        }
      },
      {
        "name": "SalesOrder",
        "platform": "SAP",
        "timestamp": "2026-03-03T09:30:00Z",
        "data": {
          "VBELN": "8000554433",
          "KUNNR": "1092837465",
          "customer_id": "CUST-8844",
          "contact_id": "CON-1122",
          "customerEmail": "riley.q@enterprise.com",
          "NETWR": "15000.00",
          "WAERK": "USD"
        }
      },
      {
        "name": "ContactInitiated",
        "platform": "CXone",
        "timestamp": "2026-03-03T11:00:00Z",
        "data": {
          "transcript_id": "TXN_RILEY_001_INIT",
          "contact_id": "CON-1122",
          "customer_id": "CUST-8844",
          "customer_email": "riley.q@enterprise.com",
          "transcript_text": "System Event: Riley Quinn initiated chat regarding SAP Order 8000554433."
        }
      },
      {
        "name": "AgentAssigned",
        "platform": "CXone",
        "timestamp": "2026-03-03T11:01:45Z",
        "data": {
          "transcript_id": "TXN_RILEY_001_ASGN",
          "contact_id": "CON-1122",
          "customer_id": "CUST-8844",
          "customer_email": "riley.q@enterprise.com",
          "transcript_text": "System Event: Agent 'Sam' assigned to high-priority enterprise chat."
        }
      },
      {
        "name": "TranscriptSegment",
        "platform": "CXone",
        "timestamp": "2026-03-03T11:05:00Z",
        "data": {
          "transcript_id": "TXN_RILEY_001_SEG1",
          "contact_id": "CON-1122",
          "customer_id": "CUST-8844",
          "customer_email": "riley.q@enterprise.com",
          "transcript_text": "Riley Quinn: My Salesforce rep said the deal was done, but SAP is showing a block on the delivery."
        }
      },
      {
        "name": "ServiceRequest",
        "platform": "ServiceNow",
        "timestamp": "2026-03-03T11:15:00Z",
        "data": {
          "incident_number": "INC005599",
          "requestId": "req-a1-b2-c3",
          "customer_id": "CUST-8844",
          "contact_id": "CON-1122",
          "customerEmail": "riley.q@enterprise.com",
          "urgencyScore": 10,
          "status": "active",
          "sys_id": "998877665544332211abcdef00998877"
        }
      },
      {
        "name": "ContactCompleted",
        "platform": "CXone",
        "timestamp": "2026-03-03T11:25:00Z",
        "data": {
          "transcript_id": "TXN_RILEY_001_END",
          "contact_id": "CON-1122",
          "customer_id": "CUST-8844",
          "customer_email": "riley.q@enterprise.com",
          "transcript_text": "System Event: Sam disconnected. Riley informed that INC005599 is escalated to logistics."
        }
      }
    ]
}