sample_customer_journey_data1 = {
    "customer": "Robin Banks",
    "journey_events": [
      {
        "name": "Opportunity",
        "platform": "Salesforce",
        "timestamp": "2026-03-01T10:00:00Z",
        "data": {
          "OppId": "OPP-990011",
          "Stage": "Closed-Won",
          "customer_id": "CUST4455",
          "contact_id": "12345678",
          "customerEmail": "robin.banks@fintech.com"
        }
      },
      {
        "name": "SalesOrder",
        "platform": "SAP",
        "timestamp": "2026-03-01T11:30:00Z",
        "data": {
          "VBELN": "80005511",
          "KUNNR": "1092837465",
          "customer_id": "CUST4455",
          "contact_id": "12345678",
          "customerEmail": "robin.banks@fintech.com",
          "NETWR": "8200.00",
          "WAERK": "USD"
        }
      },
      {
        "name": "Transcript",
        "platform": "CXone",
        "timestamp": "2026-03-01T14:00:00Z",
        "data": {
          "transcript_id": "TXN_ROBIN_01",
          "contact_id": "12345678",
          "customer_id": "CUST4455",
          "customer_email": "robin.banks@fintech.com",
          "transcript_text": "Robin: My Salesforce rep said order 80005511 would ship today, but the SAP portal says it is backordered. I need this for a launch tomorrow!"
        }
      },
      {
        "name": "ServiceRequest",
        "platform": "ServiceNow",
        "timestamp": "2026-03-01T14:15:00Z",
        "data": {
          "incident_number": "INC001122",
          "requestId": "req-99-88-77",
          "customer_id": "CUST4455",
          "contact_id": "12345678",
          "customerEmail": "robin.banks@fintech.com",
          "urgencyScore": 9,
          "status": "active",
          "sys_id": "aa11bb22cc33dd44ee55ff6600112233"
        }
      }
    ]
}