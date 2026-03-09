sample_customer_journey_data1 = {
	"customer": "Alex Rivera",
	"journey_summary": "Phase 2: Full granular stitching across Salesforce, SAP, CXone, and ServiceNow tracking a supply chain resolution.",
	"journey_events": [
		{
			"name": "Opportunity_Won",
			"platform": "Salesforce",
			"timestamp": "2026-03-01T08:00:00Z",
			"data": {
				"OppId": "OPP-12345",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		},
		{
			"name": "Order_Step_Created",
			"platform": "SAP",
			"timestamp": "2026-03-01T08:30:00Z",
			"data": {
				"VBELN": "8000123",
				"status": "In_Creation",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		},
		{
			"name": "Order_Step_Delivery_Block",
			"platform": "SAP",
			"timestamp": "2026-03-01T09:00:00Z",
			"data": {
				"VBELN": "8000123",
				"status": "Blocked_Inventory_Shortage",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		},
		{
			"name": "ContactInitiated",
			"platform": "CXone",
			"timestamp": "2026-03-01T10:00:00Z",
			"data": {
				"transcript_id": "TXN_INIT_99",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customer_email": "alex.rivera@example.com",
				"transcript_text": "System Event: Alex Rivera initiated chat."
			}
		},
		{
			"name": "TranscriptSegment",
			"platform": "CXone",
			"timestamp": "2026-03-01T10:05:00Z",
			"data": {
				"transcript_id": "TXN_MSG_99",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customer_email": "alex.rivera@example.com",
				"transcript_text": "Alex: I see order 8000123 is blocked. Please swap for an in-stock item."
			}
		},
		{
			"name": "ServiceRequest_Created",
			"platform": "ServiceNow",
			"timestamp": "2026-03-01T10:15:00Z",
			"data": {
				"incident_number": "INC-8822",
				"status": "New",
				"urgencyScore": 7,
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		},
		{
			"name": "ServiceRequest_Assigned",
			"platform": "ServiceNow",
			"timestamp": "2026-03-01T10:20:00Z",
			"data": {
				"incident_number": "INC-8822",
				"status": "Assigned",
				"urgencyScore": 7,
				"assigned_to": "Logistics_Team",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		},
		{
			"name": "ServiceRequest_WorkNote",
			"platform": "ServiceNow",
			"timestamp": "2026-03-01T10:45:00Z",
			"data": {
				"incident_number": "INC-8822",
				"status": "Work_in_Progress",
				"urgencyScore": 7,
				"work_note": "Inventory swap approved for Order 8000123. Releasing block in SAP.",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		},
		{
			"name": "ServiceRequest_Resolved",
			"platform": "ServiceNow",
			"timestamp": "2026-03-01T11:00:00Z",
			"data": {
				"incident_number": "INC-8822",
				"status": "Resolved",
				"urgencyScore": 7,
				"resolution_code": "Item_Substituted",
				"customer_id": "CUST-101",
				"contact_id": "CNT-552211",
				"customerEmail": "alex.rivera@example.com"
			}
		}
	]
}