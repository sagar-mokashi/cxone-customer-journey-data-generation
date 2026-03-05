sample_customer_journey_data2 = {
    "customer": "Jordan Lee",
    "journey_events": [
      {
        "name": "AccountUpdate",
        "platform": "Salesforce",
        "timestamp": "2026-03-02T09:00:00Z",
        "data": {
          "OppId": "OPP-556677",
          "Stage": "Closed-Won",
          "customer_id": "CUST2233",
          "contact_id": "99887766",
          "customerEmail": "j.lee@global.org"
        }
      },
      {
        "name": "SalesOrder",
        "platform": "SAP",
        "timestamp": "2026-03-02T10:00:00Z",
        "data": {
          "VBELN": "80007722",
          "KUNNR": "1092837465",
          "customer_id": "CUST2233",
          "contact_id": "99887766",
          "customerEmail": "j.lee@global.org",
          "NETWR": "1200.00",
          "WAERK": "USD"
        }
      },
      {
        "name": "Transcript",
        "platform": "CXone",
        "timestamp": "2026-03-02T11:00:00Z",
        "data": {
          "transcript_id": "TXN_JORDAN_02",
          "contact_id": "99887766",
          "customer_id": "CUST2233",
          "customer_email": "j.lee@global.org",
          "transcript_text": "Jordan: I'm looking at invoice 80007722. It doesn't include the 15% discount we just negotiated in our latest Salesforce contract. Can you fix the total?"
        }
      },
      {
        "name": "ServiceRequest",
        "platform": "ServiceNow",
        "timestamp": "2026-03-02T11:20:00Z",
        "data": {
          "incident_number": "INC003344",
          "requestId": "req-11-22-33",
          "customer_id": "CUST2233",
          "contact_id": "99887766",
          "customerEmail": "j.lee@global.org",
          "urgencyScore": 5,
          "status": "active",
          "sys_id": "ff00ee11dd22cc33bb44aa5566778899"
        }
      }
    ]
}