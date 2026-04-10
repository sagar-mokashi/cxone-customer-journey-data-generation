sample_dirty_customer_journey_data1 = {
	"customer_profile": {
		"master_id": "CUST-GLOBAL-OKAFOR-001",
		"demographics": {
			"name": "David Okafor",
			"region": "EMEA",
			"country": "Nigeria",
			"industry": "Logistics & Supply Chain",
			"segment": "Enterprise_VIP"
		},
		"account_status": {
			"tenure_months": 48,
			"current_subscription": "Standard_Fleet_Management",
			"account_health_score": 82,
			"product_subscriptions": [
				"Fleet_Tracking_v2",
				"API_Basic_Access"
			]
		},
		"identity_resolution_map": {
			"customer_id": "CUST0020",
			"contact_id": "50000019",
			"visitor_ids": [
				"VISITOR-LOG-455",
				"ANON_USER_NEW"
			],
			"emails": [
				"d.okafor@globallogistics.ng"
			],
			"system_ids": {
				"sap_kunnr": "0001000019",
				"sf_lead_id": "LD-4455",
				"sf_opp_id": "OPP-9988",
				"sn_sys_id": "4d5e6f7a8b9c0123def0234567890123"
			}
		}
	},
	"journey_summary": {
		"journey_id": "JRN-2026-UPGRADE-001",
		"overall_declared_intent": "Product_Tier_Upgrade",
		"overall_inferred_intent": "Technical_Self_Service_Frustration",
		"journey_status": "Completed_with_Friction",
		"description": "David Okafor's Phase 6 journey. Combines all 5 previous phases with profile overlays and intent markers to resolve identity gaps and dirty data."
	},
	"journey_events": [
		{
			"event_id": "EVT-001",
			"name": "Web_Session_Started",
			"platform": "Web",
			"timestamp": "2026-04-15T13:00:00Z",
			"inferred_intent": "Researching_Upgrade_Feasibility",
			"description": "David starts a web session. ISSUE: customer_id is None. STITCHED: Linked via visitor_id.",
			"data": {
				"visitor_id": "VISITOR-LOG-455",
				"customer_id": None,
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
			"inferred_intent": "Price_Sensitivity_Check",
			"description": "Standard page view on the pricing tier.",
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
			"declared_intent": "Initiate_Upgrade",
			"description": "User clicks the upgrade CTA.",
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
			"declared_intent": "Request_Sales_Contact",
			"description": "Sales form submission. ISSUE: session_id missing. STITCHED: Linked via visitor_id.",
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
			"description": "New lead generated in Salesforce.",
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
			"description": "Lead moves to Qualified status.",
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
			"description": "Discovery phase of the deal.",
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
			"description": "Negotiation stage.",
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
			"description": "Deal closed-won.",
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
			"description": "SAP Order creation.",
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
			"description": "Contract approval pending in SAP.",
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
			"description": "Order approved for provisioning.",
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
			"description": "Delay detected in SAP.",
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
			"declared_intent": "Check_Upgrade_Status",
			"description": "Customer chat initiation.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"summary": "Customer David Okafor initiated chat requesting status update..."
			}
		},
		{
			"event_id": "EVT-015",
			"name": "Interaction_Step_Inquiry",
			"platform": "CXone",
			"timestamp": "2026-04-16T11:00:01Z",
			"description": "Duplicate chat inquiry event. ISSUE: Identical payload.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"summary": "Customer David Okafor initiated chat requesting status update..."
			}
		},
		{
			"event_id": "EVT-016",
			"name": "Parallel_CRM_Account_Audit",
			"platform": "Salesforce",
			"timestamp": "2026-04-16T11:05:00Z",
			"description": "Back-office account audit.",
			"data": {
				"OppId": "OPP-9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customerEmail": "d.okafor@globallogistics.ng",
				"status": "Account_Entitlements_Review_Triggered"
			}
		},
		{
			"event_id": "EVT-017",
			"name": "MidOffice_Technical_Search",
			"platform": "CXone",
			"timestamp": "2026-04-16T11:10:00Z",
			"inferred_intent": "Internal_Knowledge_Search",
			"description": "Worker searches for API guides.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"worker_action": "Search_API_Provisioning_Guides_Premium"
			}
		},
		{
			"event_id": "EVT-018",
			"name": "Interaction_Step_AgentEscalation",
			"platform": "CXone",
			"timestamp": "2026-04-16T11:15:00Z",
			"description": "Escalation to technical team.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"summary": "Agent identified that premium tier upgrade requires manual API configuration..."
			}
		},
		{
			"event_id": "EVT-019",
			"name": "ServiceRequest_Created",
			"platform": "ServiceNow",
			"timestamp": "2026-04-16T11:20:00Z",
			"description": "Support ticket creation. ISSUE: Partially masked contact_id.",
			"data": {
				"requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
				"incident_number": "INC-998800",
				"status": "New",
				"urgencyScore": 8,
				"sys_id": "4d5e6f7a8b9c0123def0234567890123",
				"customer_id": "CUST0020",
				"contact_id": "********",
				"customerEmail": "d.okafor@globallogistics.ng"
			}
		},
		{
			"event_id": "EVT-020",
			"name": "BackOffice_Ticket_Routing",
			"platform": "ServiceNow",
			"timestamp": "2026-04-16T11:22:00Z",
			"description": "Ticket routed to DevOps.",
			"data": {
				"requestId": "d4e5f6a7-b8c9-0123-def0-234567890123",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customerEmail": "d.okafor@globallogistics.ng",
				"action": "Routing_to_API_DevOps_Team"
			}
		},
		{
			"event_id": "EVT-021",
			"name": "ServiceRequest_Assigned",
			"platform": "ServiceNow",
			"timestamp": "2026-04-16T11:25:00Z",
			"description": "Ticket assigned to team.",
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
			"event_id": "EVT-022",
			"name": "MidOffice_Entitlement_Verification",
			"platform": "CXone",
			"timestamp": "2026-04-16T11:45:00Z",
			"description": "Entitlement check.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"action": "Verified_Premium_Contract_Active"
			}
		},
		{
			"event_id": "EVT-023",
			"name": "ServiceRequest_WorkNote",
			"platform": "ServiceNow",
			"timestamp": "2026-04-16T12:00:00Z",
			"description": "First work note added.",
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
			"event_id": "EVT-024",
			"name": "Parallel_SAP_Environment_Prep",
			"platform": "SAP",
			"timestamp": "2026-04-16T12:15:00Z",
			"description": "Environment preparation in SAP.",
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
			"event_id": "EVT-025",
			"name": "ServiceRequest_WorkNote",
			"platform": "ServiceNow",
			"timestamp": "2026-04-16T12:45:00Z",
			"description": "Configuration completed work note.",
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
			"event_id": "EVT-026",
			"name": "Order_Step_Provisioning_Complete",
			"platform": "SAP",
			"timestamp": "2026-04-16T13:00:00Z",
			"description": "Provisioning complete. ISSUE: No IDs in payload. STITCHED: Mapped via VBELN 8000998877.",
			"data": {
				"VBELN": "8000998877",
				"KUNNR": "0001000019",
				"status": "Provisioning_Complete",
				"customer_id": None,
				"contact_id": None,
				"customerEmail": None
			}
		},
		{
			"event_id": "EVT-027",
			"name": "Order_Step_Active",
			"platform": "SAP",
			"timestamp": "2026-04-16T13:15:00Z",
			"description": "Final service activation. ISSUE: Out-of-order timestamp.",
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
			"event_id": "EVT-028",
			"name": "ServiceRequest_Resolved",
			"platform": "ServiceNow",
			"timestamp": "2026-04-16T13:30:00Z",
			"description": "Support ticket resolution.",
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
			"event_id": "EVT-029",
			"name": "Contact_Step_Disposition",
			"platform": "CXone",
			"timestamp": "2026-04-16T13:50:00Z",
			"description": "Interaction dispositioned.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"disposition_code": "Provisioning_Success_API_Enabled"
			}
		},
		{
			"event_id": "EVT-030",
			"name": "Contact_Step_ACW",
			"platform": "CXone",
			"timestamp": "2026-04-16T13:55:00Z",
			"description": "After-call work timer.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"acw_duration": "120s"
			}
		},
		{
			"event_id": "EVT-031",
			"name": "Interaction_Step_Resolution",
			"platform": "CXone",
			"timestamp": "2026-04-16T14:00:00Z",
			"description": "Agent confirms resolution with David.",
			"data": {
				"transcript_id": "TXN_INIT_9988",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customer_email": "d.okafor@globallogistics.ng",
				"summary": "Agent confirmed premium tier upgrade is complete..."
			}
		},
		{
			"event_id": "EVT-032",
			"name": "Opportunity_Updated",
			"platform": "Salesforce",
			"timestamp": "2026-04-16T14:05:00Z",
			"description": "Final CRM opportunity update.",
			"data": {
				"OppId": "OPP-9988",
				"Stage": "Closed-Won",
				"notes": "Premium tier upgrade completed successfully.",
				"customer_id": "CUST0020",
				"contact_id": "50000019",
				"customerEmail": "d.okafor@globallogistics.ng"
			}
		},
		{
			"event_id": "EVT-033",
			"name": "Ghost_Interaction_Start",
			"platform": "Web_Chat",
			"timestamp": "2026-04-16T16:30:00Z",
			"inferred_intent": "Post_Upgrade_Technical_Failure",
			"description": "Identity Stitching Failure. David returns via guest browser. STITCHED: Resolved via identity map for PoC validation.",
			"data": {
				"session_id": "GHOST-SESSION-888",
				"visitor_id": "ANON_USER_NEW",
				"customer_id": None,
				"contact_id": None,
				"customer_email": None
			}
		},
		{
			"event_id": "EVT-034",
			"name": "Ghost_Interaction_Message",
			"platform": "Web_Chat",
			"timestamp": "2026-04-16T16:32:00Z",
			"declared_intent": "Technical_Issue_Report",
			"description": "Ghost session text linkage. STITCHED: Linked back to CUST0020 via order_ref.",
			"data": {
				"session_id": "GHOST-SESSION-888",
				"chat_text": "Checking on the API keys for order 8000998877, they aren't working in my sandbox.",
				"extracted_entities": {
					"order_ref": "8000998877"
				}
			}
		}
	],
	"output_summary": {
		"summary_metadata": {
			"total_dirty_events_detected": 5,
			"total_intents_mapped": 6,
			"primary_friction_node": "EVT-013 (Provisioning Delay)"
		},
		"dirty_events": [
			{
				"event_id": "EVT-001",
				"reason_dirty": "Anonymous entry without authentication cookies.",
				"missing_fields": [
					"customer_id",
					"session_id"
				]
			},
			{
				"event_id": "EVT-015",
				"reason_dirty": "Platform race condition creating exact duplicate timestamp/payload.",
				"missing_fields": [
					"unique_transaction_token"
				]
			},
			{
				"event_id": "EVT-019",
				"reason_dirty": "PII masking logic obscured primary linkage ID.",
				"missing_fields": [
					"contact_id"
				]
			},
			{
				"event_id": "EVT-026",
				"reason_dirty": "SAP outbound payload omitted identity block.",
				"missing_fields": [
					"customer_id",
					"contact_id",
					"customerEmail"
				]
			},
			{
				"event_id": "EVT-033",
				"reason_dirty": "Unrecognized visitor on new device/browser.",
				"missing_fields": [
					"customer_id",
					"visitor_id_mapped"
				]
			}
		],
		"declared_intents": [
			{
				"event_id": "EVT-003",
				"intent_label": "Initiate_Upgrade",
				"logic": "Click action on premium_tier_cta"
			},
			{
				"event_id": "EVT-014",
				"intent_label": "Check_Upgrade_Status",
				"logic": "Customer query: 'requesting status update'"
			},
			{
				"event_id": "EVT-034",
				"intent_label": "Technical_Issue_Report",
				"logic": "they aren't working in my sandbox"
			}
		],
		"inferred_intents": [
			{
				"event_id": "EVT-001",
				"intent_label": "Researching_Upgrade_Feasibility",
				"logic": "User spent >300s on /api-documentation followed by /pricing."
			},
			{
				"event_id": "EVT-017",
				"intent_label": "Internal_Knowledge_Search",
				"logic": "Worker-led search for manual provisioning documentation"
			},
			{
				"event_id": "EVT-033",
				"intent_label": "Post_Upgrade_Technical_Failure",
				"logic": "Anonymous chat occurring <4 hours after service activation signal"
			}
		]
	}
}