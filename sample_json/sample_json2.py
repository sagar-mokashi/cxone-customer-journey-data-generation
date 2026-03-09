sample_customer_journey_data2 ={
	"customer": "Sam Taylor",
	"journey_summary": "Phase 2: Comprehensive granular journey starting with a Salesforce tier upgrade, leading to SAP provisioning, a CXone verification chat, and a ServiceNow technical configuration lifecycle.",
	"journey_events": [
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
			"name": "ContactInitiated",
			"platform": "CXone",
			"timestamp": "2026-03-04T11:00:00Z",
			"data": {
				"transcript_id": "TXN_SAM_101",
				"customer_id": "CUST-707",
				"contact_id": "CNT-889900",
				"customer_email": "s.taylor@enterprise.io",
				"transcript_text": "System Event: Sam Taylor initiated chat."
			}
		},
		{
			"name": "TranscriptSegment",
			"platform": "CXone",
			"timestamp": "2026-03-04T11:05:00Z",
			"data": {
				"transcript_id": "TXN_SAM_102",
				"customer_id": "CUST-707",
				"contact_id": "CNT-889900",
				"customer_email": "s.taylor@enterprise.io",
				"transcript_text": "Sam: We just upgraded to the Enterprise tier in Salesforce, but my SAP order 9000551 shows a provisioning error. Can you help?"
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
		}
	]
}