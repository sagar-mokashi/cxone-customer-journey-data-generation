sample_customer_journey_data2 = {
    "customer": "Taylor Wong",
    "journey_events": [
      {
        "name": "ContactUpdate",
        "platform": "Salesforce",
        "timestamp": "2026-03-04T09:00:00Z",
        "data": {
          "OppId": "OPP-112233",
          "Stage": "Closed-Won",
          "customer_id": "CUST-7766",
          "contact_id": "CON-9900",
          "customerEmail": "t.wong@business.com"
        }
      },
      {
        "name": "SalesOrder",
        "platform": "SAP",
        "timestamp": "2026-03-04T10:30:00Z",
        "data": {
          "VBELN": "9000112233",
          "KUNNR": "1092837465",
          "customer_id": "CUST-7766",
          "contact_id": "CON-9900",
          "customerEmail": "t.wong@business.com",
          "NETWR": "3200.00",
          "WAERK": "USD"
        }
      },
      {
        "name": "ContactInitiated",
        "platform": "CXone",
        "timestamp": "2026-03-04T13:00:00Z",
        "data": {
          "transcript_id": "TXN_TWONG_88_INIT",
          "contact_id": "CON-9900",
          "customer_id": "CUST-7766",
          "customer_email": "t.wong@business.com",
          "transcript_text": "System Event: Taylor Wong initiated a support session."
        }
      },
      {
        "name": "AgentAssigned",
        "platform": "CXone",
        "timestamp": "2026-03-04T13:02:10Z",
        "data": {
          "transcript_id": "TXN_TWONG_88_ASGN",
          "contact_id": "CON-9900",
          "customer_id": "CUST-7766",
          "customer_email": "t.wong@business.com",
          "transcript_text": "System Event: Agent 'Jamie' assigned to session."
        }
      },
      {
        "name": "TranscriptSegment",
        "platform": "CXone",
        "timestamp": "2026-03-04T13:10:00Z",
        "data": {
          "transcript_id": "TXN_TWONG_88_SEG1",
          "contact_id": "CON-9900",
          "customer_id": "CUST-7766",
          "customer_email": "t.wong@business.com",
          "transcript_text": "Taylor Wong: My Salesforce profile shows a 10% loyalty discount, but SAP order 9000112233 charged full price."
        }
      },
      {
        "name": "ServiceRequest",
        "platform": "ServiceNow",
        "timestamp": "2026-03-04T13:45:00Z",
        "data": {
          "incident_number": "INC-882200",
          "requestId": "req-z9-y8-x7",
          "customer_id": "CUST-7766",
          "contact_id": "CON-9900",
          "customerEmail": "t.wong@business.com",
          "urgencyScore": 5,
          "status": "active",
          "sys_id": "11223344556677889900aabbccddeeff"
        }
      },
      {
        "name": "ContactCompleted",
        "platform": "CXone",
        "timestamp": "2026-03-04T14:00:00Z",
        "data": {
          "transcript_id": "TXN_TWONG_88_END",
          "contact_id": "CON-9900",
          "customer_id": "CUST-7766",
          "customer_email": "t.wong@business.com",
          "transcript_text": "System Event: Jamie ended chat. Credit adjustment request INC-882200 submitted."
        }
      }
    ]
}