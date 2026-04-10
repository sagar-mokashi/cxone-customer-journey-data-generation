sample_dirty_customer_journey_data2 = {
	"customer_profile": {
		"master_id": "CUST-GLOBAL-CHEN-8821",
		"demographics": {
			"name": "Maria Chen",
			"region": "APAC",
			"industry": "Healthcare Technology",
			"segment": "Strategic_Account"
		},
		"identity_resolution_map": {
			"customer_id": "CUST0010",
			"contact_id": "50000009",
			"visitor_ids": [
				"VISITOR-HEALTH-201"
			],
			"emails": [
				"maria.chen@healthtechsolutions.com"
			],
			"system_ids": {
				"sap_kunnr": "0001000009",
				"sf_lead_id": "LD-8821",
				"sf_opp_id": "OPP-7734",
				"sn_sys_id": "a1b2c3d4e5f67890abcd123456789012"
			}
		}
	},
	"journey_summary": {
		"journey_id": "JRN-2026-DISPUTE-776",
		"overall_declared_intent": "Billing_Dispute_Resolution",
		"overall_inferred_intent": "Financial_Risk_Mitigation",
		"journey_status": "Resolved_With_Credit"
	},
	"journey_events": [
		{
			"event_id": "EVT-M-001",
			"name": "Web_Session_Started",
			"platform": "Web",
			"timestamp": "2026-04-10T08:30:00Z",
			"description": "Maria starts a billing-related web session with identity fields still missing.",
			"data": {
				"visitor_id": "VISITOR-HEALTH-201",
				"customer_id": None,
				"contact_id": None,
				"landing_page": "/billing/invoice-history"
			}
		},
		{
			"event_id": "EVT-M-002",
			"name": "Page_View",
			"platform": "Web",
			"timestamp": "2026-04-10T08:35:00Z",
			"description": "The customer reviews the detailed invoice page for the disputed bill.",
			"data": {
				"visitor_id": "VISITOR-HEALTH-201",
				"customer_id": "CUST0010",
				"contact_id": "50000009",
				"page_url": "/billing/invoice-detail/INV-2024-8876"
			}
		},
		{
			"event_id": "EVT-M-003",
			"name": "Tag_Manager_Event",
			"platform": "GTM",
			"timestamp": "2026-04-10T08:40:00Z",
			"description": "Maria clicks to download the invoice PDF for closer review.",
			"data": {
				"visitor_id": "VISITOR-HEALTH-201",
				"customer_id": "CUST0010",
				"event_object": "download_button",
				"event_action": "click",
				"metadata": {
					"document_type": "invoice_pdf",
					"invoice_number": "INV-2024-8876"
				}
			}
		},
		{
			"event_id": "EVT-M-004",
			"name": "Tag_Manager_Event",
			"platform": "GTM",
			"timestamp": "2026-04-10T08:45:00Z",
			"description": "The customer initiates a billing dispute from the invoice screen.",
			"data": {
				"visitor_id": "VISITOR-HEALTH-201",
				"customer_id": "CUST0010",
				"event_object": "dispute_button",
				"event_action": "click",
				"metadata": {
					"invoice_number": "INV-2024-8876",
					"disputed_amount": "12500.00"
				}
			}
		},
		{
			"event_id": "EVT-M-005",
			"name": "Lead_Created",
			"platform": "Salesforce",
			"timestamp": "2026-03-15T10:00:00Z",
			"description": "A Salesforce lead is created earlier in the customer lifecycle.",
			"data": {
				"LeadId": "LD-8821",
				"Status": "New",
				"customer_id": "CUST0010",
				"customerEmail": "maria.chen@healthtechsolutions.com"
			}
		},
		{
			"event_id": "EVT-M-006",
			"name": "Lead_Converted",
			"platform": "Salesforce",
			"timestamp": "2026-03-18T14:30:00Z",
			"description": "The original lead is converted to a qualified opportunity path.",
			"data": {
				"LeadId": "LD-8821",
				"ConvertedStatus": "Qualified",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-007",
			"name": "Opportunity_Stage_Discovery",
			"platform": "Salesforce",
			"timestamp": "2026-03-20T09:00:00Z",
			"description": "The sales opportunity enters the discovery stage.",
			"data": {
				"OppId": "OPP-7734",
				"Stage": "Discovery",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-008",
			"name": "Opportunity_Stage_Negotiation",
			"platform": "Salesforce",
			"timestamp": "2026-03-25T11:00:00Z",
			"description": "Commercial terms move into negotiation in Salesforce.",
			"data": {
				"OppId": "OPP-7734",
				"Stage": "Negotiation",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-009",
			"name": "Opportunity_Won",
			"platform": "Salesforce",
			"timestamp": "2026-04-01T15:00:00Z",
			"description": "The opportunity is marked closed-won before billing issues emerge.",
			"data": {
				"OppId": "OPP-7734",
				"Stage": "Closed-Won",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-010",
			"name": "Order_Step_Created",
			"platform": "SAP",
			"timestamp": "2026-04-02T09:00:00Z",
			"description": "SAP creates the commercial order tied to the customer account.",
			"data": {
				"VBELN": "8000445566",
				"KUNNR": "0001000009",
				"status": "In_Creation",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-011",
			"name": "Order_Step_Released",
			"platform": "SAP",
			"timestamp": "2026-04-02T10:30:00Z",
			"description": "The order is released forward into the billing flow.",
			"data": {
				"VBELN": "8000445566",
				"status": "Released_For_Billing",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-012",
			"name": "Order_Step_Billing_Error",
			"platform": "SAP",
			"timestamp": "2026-04-05T08:00:00Z",
			"description": "SAP detects a billing error caused by duplicate invoice items.",
			"data": {
				"VBELN": "8000445566",
				"status": "Billing_Error_Duplicate_Items",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-013",
			"name": "Order_Step_Invoice_Generated",
			"platform": "SAP",
			"timestamp": "2026-04-05T09:00:00Z",
			"description": "An invoice is generated, but the billing record still carries known errors.",
			"data": {
				"invoice_number": "INV-2024-8876",
				"status": "Invoice_Generated_With_Errors",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-014",
			"name": "Interaction_Step_Inquiry",
			"platform": "CXone",
			"timestamp": "2026-04-10T09:00:00Z",
			"description": "Maria opens a CXone interaction to dispute the invoice charge.",
			"data": {
				"transcript_id": "TXN_MARIA_5009",
				"customer_id": "CUST0010",
				"summary": "Customer initiated chat regarding Invoice INV-2024-8876"
			}
		},
		{
			"event_id": "EVT-M-015",
			"name": "Parallel_CRM_Ticket_Sync",
			"platform": "Salesforce",
			"timestamp": "2026-04-10T09:02:00Z",
			"description": "Salesforce is updated in parallel with the live support interaction.",
			"data": {
				"OppId": "OPP-7734",
				"customer_id": "CUST0010",
				"notes": "Syncing chat status"
			}
		},
		{
			"event_id": "EVT-M-016",
			"name": "Parallel_SAP_Account_Check",
			"platform": "SAP",
			"timestamp": "2026-04-10T09:05:00Z",
			"description": "A live SAP account verification runs while the dispute is being handled.",
			"data": {
				"VBELN": "8000445566",
				"status": "Live_Account_Verification",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-017",
			"name": "MidOffice_Knowledge_Retrieval",
			"platform": "CXone",
			"timestamp": "2026-04-10T09:10:00Z",
			"description": "The agent retrieves billing dispute guidance from the knowledge base.",
			"data": {
				"transcript_id": "TXN_MARIA_5009",
				"worker_action": "Retrieved KB-Healthcare-Dispute-Protocols",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-018",
			"name": "Interaction_Step_AgentEscalation",
			"platform": "CXone",
			"timestamp": "2026-04-10T09:15:00Z",
			"description": "The agent confirms the discrepancy and escalates the case.",
			"data": {
				"summary": "Confirmed billing discrepancy",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-019",
			"name": "ServiceRequest_Created",
			"platform": "ServiceNow",
			"timestamp": "2026-04-10T09:20:00Z",
			"description": "A ServiceNow request is created with masked customer identifiers.",
			"data": {
				"incident_number": "INC-990011",
				"customer_id": "********",
				"contact_id": "********"
			}
		},
		{
			"event_id": "EVT-M-020",
			"name": "BackOffice_Escalation_Routing",
			"platform": "ServiceNow",
			"timestamp": "2026-04-10T09:22:00Z",
			"description": "The case is routed to the finance L2 back-office review queue.",
			"data": {
				"action": "Routing_to_Finance_L2_Review",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-021",
			"name": "ServiceRequest_Assigned",
			"platform": "ServiceNow",
			"timestamp": "2026-04-10T09:25:00Z",
			"description": "Ownership of the dispute is assigned to the billing team.",
			"data": {
				"assigned_to": "Billing_Dispute_Team",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-022",
			"name": "MidOffice_Supervisor_Review",
			"platform": "CXone",
			"timestamp": "2026-04-10T10:00:00Z",
			"description": "A supervisor validates that the disputed charge is duplicated.",
			"data": {
				"action": "Supervisor_Validated_Duplicate_Charge",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-023",
			"name": "ServiceRequest_WorkNote",
			"platform": "ServiceNow",
			"timestamp": "2026-04-10T10:30:00Z",
			"description": "A work note records the confirmed duplicate line-item amount.",
			"data": {
				"work_note": "Confirmed duplicate line items totaling $12,500",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-024",
			"name": "BackOffice_Fulfillment_Approval",
			"platform": "SAP",
			"timestamp": "2026-04-10T10:45:00Z",
			"description": "SAP approves the internal workflow to issue a credit memo.",
			"data": {
				"status": "Credit_Memo_Workflow_Approved",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-025",
			"name": "Order_Step_Credit_Memo_Created",
			"platform": "SAP",
			"timestamp": "2026-04-10T11:00:00Z",
			"description": "A credit memo order is created for the disputed amount.",
			"data": {
				"VBELN": "8000445567",
				"credit_amount": "12500.00",
				"OppId": None,
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-026",
			"name": "Order_Step_Credit_Memo_Approved",
			"platform": "SAP",
			"timestamp": "2026-04-10T13:00:00Z",
			"description": "The credit memo is approved, but customer and contact identifiers are missing.",
			"data": {
				"VBELN": "8000445567",
				"status": "Approved",
				"customer_id": None,
				"contact_id": None
			}
		},
		{
			"event_id": "EVT-M-027",
			"name": "ServiceRequest_WorkNote",
			"platform": "ServiceNow",
			"timestamp": "2026-04-10T13:15:00Z",
			"description": "A work note confirms the approved credit memo and next customer notification step.",
			"data": {
				"work_note": "Credit memo approved. Notifying customer.",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-028",
			"name": "ServiceRequest_Resolved",
			"platform": "ServiceNow",
			"timestamp": "2026-04-10T13:30:00Z",
			"description": "The incident is marked resolved after the billing correction is completed.",
			"data": {
				"resolution_code": "Billing_Error_Corrected",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-029",
			"name": "Contact_Step_Disposition",
			"platform": "CXone",
			"timestamp": "2026-04-10T13:40:00Z",
			"description": "The contact is dispositioned as resolved in CXone.",
			"data": {
				"disposition": "Resolved",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-030",
			"name": "Contact_Step_ACW",
			"platform": "CXone",
			"timestamp": "2026-04-10T13:42:00Z",
			"description": "The agent completes after-call work for the billing dispute interaction.",
			"data": {
				"acw_time": "180s",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-031",
			"name": "Interaction_Step_Resolution",
			"platform": "CXone",
			"timestamp": "2026-04-10T13:45:00Z",
			"description": "The customer is informed that refund processing has started.",
			"data": {
				"summary": "Refund processing initiated",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-032",
			"name": "Opportunity_Updated",
			"platform": "Salesforce",
			"timestamp": "2026-04-10T14:00:00Z",
			"description": "Salesforce records a final opportunity update after resolution.",
			"data": {
				"OppId": "OPP-7734",
				"Stage": "Closed-Won",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-033",
			"name": "Post_Journey_Web_Check",
			"platform": "Web",
			"timestamp": "2026-04-10T16:00:00Z",
			"description": "Maria returns to the billing portal to verify the updated invoice history.",
			"data": {
				"visitor_id": "VISITOR-HEALTH-201",
				"page_url": "/billing/invoice-history",
				"customer_id": "CUST0010"
			}
		},
		{
			"event_id": "EVT-M-034",
			"name": "NPS_Survey_Submitted",
			"platform": "Qualtrics",
			"timestamp": "2026-04-10T17:00:00Z",
			"description": "The customer submits positive survey feedback after the dispute is resolved.",
			"data": {
				"score": 9,
				"comment": "Dispute handled professionally",
				"customer_id": "CUST0010"
			}
		}
	],
	"output_summary": {
		"summary_metadata": {
			"total_dirty_events_detected": 4,
			"total_intents_mapped": 6,
			"primary_friction_node": "EVT-M-012"
		},
		"dirty_events": [
			{
				"event_id": "EVT-M-001",
				"reason_dirty": "Anonymous session entry points.",
				"missing_fields": [
					"customer_id",
					"contact_id"
				]
			},
			{
				"event_id": "EVT-M-019",
				"reason_dirty": "PII encryption in source system prevented direct mapping.",
				"missing_fields": [
					"customer_id",
					"contact_id"
				]
			},
			{
				"event_id": "EVT-M-025",
				"reason_dirty": "None foreign key to Salesforce Opportunity.",
				"missing_fields": [
					"OppId"
				]
			},
			{
				"event_id": "EVT-M-026",
				"reason_dirty": "SAP transaction payload dropped identity context.",
				"missing_fields": [
					"customer_id",
					"contact_id"
				]
			}
		],
		"declared_intents": [
			{
				"event_id": "EVT-M-004",
				"intent_label": "Formal_Billing_Dispute",
				"logic": "User clicked 'dispute_button' for specific amount $12,500"
			},
			{
				"event_id": "EVT-M-014",
				"intent_label": "Human_Intervention_Request",
				"logic": "Initiated chat directly from invoice detail page"
			}
		],
		"inferred_intents": [
			{
				"event_id": "EVT-M-003",
				"intent_label": "Evidence_Gathering",
				"logic": "User downloaded PDF invoice immediately before launching dispute."
			},
			{
				"event_id": "EVT-M-017",
				"intent_label": "Protocol_Adherence",
				"logic": "Agent retrieved healthcare-specific dispute protocols."
			},
			{
				"event_id": "EVT-M-033",
				"intent_label": "Resolution_Verification",
				"logic": "User returned to invoice history to confirm credit reflect."
			}
		]
	}
}