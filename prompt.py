from sample_json.sample_json1 import sample_customer_journey_data1
from sample_json.sample_json2 import sample_customer_journey_data2

def generate_prompt(batch_num=1, journeys_per_batch=5):
    """
    Generate a dynamic prompt with unique ID ranges for each batch.
    
    Args:
        batch_num: Current batch number (1, 2, 3, ...)
        journeys_per_batch: Number of journeys to generate per batch (default: 5)
    
    Returns:
        Formatted prompt string with unique ID ranges
    """
    # Calculate unique ID ranges based on batch number
    # Batch 1: cust0001-cust0005, 50000000-50000004
    # Batch 2: cust0006-cust0010, 50000005-50000009
    # etc.
    
    start_cust_id_num = 1 + (batch_num - 1) * journeys_per_batch
    end_cust_id_num = start_cust_id_num + journeys_per_batch - 1
    
    # Format as CUSTXXXX
    customer_ids = [f"CUST{i:04d}" for i in range(start_cust_id_num, end_cust_id_num + 1)]
    start_cust_id = customer_ids[0]
    end_cust_id = customer_ids[-1]
    
    start_contact_id = 50000000 + (batch_num - 1) * journeys_per_batch
    end_contact_id = start_contact_id + journeys_per_batch - 1
    
    start_kunnr = 1000000 + (batch_num - 1) * journeys_per_batch
    end_kunnr = start_kunnr + journeys_per_batch - 1
    
    prompt = f"""
Role: 
- You are a Senior Data Scientist and AI Engineer. 
- Your task is to generate synthetic customer journey data for a Proof of Concept (PoC).

Objective: 
- Generate {journeys_per_batch} UNIQUE customer journeys with diverse scenarios (Batch {batch_num}).
- Each journey must consist of GRANULAR interconnected events across different platforms: CXone (Chat Transcripts) and combination of [SAP (ERP), CRM (Salesforce), and ServiceNow (ITSM)].
- PHASE 4: Include multiple events per platform showing state transitions, parallel operational steps, and business process flows (e.g., Web data, Tag manager events, Salesforce: Lead → Opportunity → Won; SAP: Order Created → Status Changes; ServiceNow: Incident lifecycle).

CRITICAL - UNIQUE ID REQUIREMENTS:
- EACH customer journey MUST have a UNIQUE customer_id from this list: {', '.join(customer_ids)}
- EACH customer journey MUST have a UNIQUE contact_id (8-digit number) in range: {start_contact_id} to {end_contact_id}
- EACH customer journey MUST have a UNIQUE SAP KUNNR (Customer Number) in range: {start_kunnr:010d} to {end_kunnr:010d}
- DO NOT repeat any customer_id, contact_id, or KUNNR within this batch
- All events in the SAME journey must share the SAME customer_id, contact_id, and customerEmail
- Different journeys MUST have different customer_id, contact_id, and emails

Story Context:
- Every JSON record must include a journey_summary field. 
- This field should briefly describe the narrative (e.g., "Alex Rivera is following up on an order that was marked as delivered but never arrived").

Identity Stitching Rule (Critical): 
- Each customer must have a consistent customerEmail across all platforms within their journey
- This is the primary key used to "stitch" the journey together.
- Each record must contain: customer_id, contact_id, customerEmail, and timestamp for identity stitching.

Schema Constraints for ServiceNow:
You must follow this custom object schema for all ServiceNow ServiceRequest records:

    requestId: UUID format (unique per event).
    customer_id: Format like CUST0001, CUST0002, etc. - MUST be unique for each journey
    contact_id: 8-digit numeric identifier (e.g., 50000000, 50000001) - MUST be unique for each journey
    customerEmail: Primary email (PII) - unique per journey.
    urgencyScore: Number (1-10).
    status: Use a consistent lifecycle per journey (either ["active", "pending", "completed", "failed"] or ["New", "Assigned", "Work_in_Progress", "Resolved"]).
    sys_id: 32-character hex string.

Platform Formatting Rules:

SAP: Use 10-digit numeric strings for KUNNR (Customer Number) and VBELN (Sales Order). Include multiple order status events (e.g., In_Creation, Delivery_Block, Provisioning_Failed).
Salesforce (Reference): Include multiple opportunity stage transitions (Lead_Converted, Opportunity_Stage_Negotiation, Opportunity_Won).
CXone: Include interaction lifecycle events (e.g., Interaction_Step_Inquiry, Interaction_Step_AgentEscalation, Interaction_Step_Resolution) with realistic conversation summaries.
ServiceNow: Include full incident lifecycle (active/pending/completed/failed OR New/Assigned/Work_in_Progress/Resolved depending on scenario style).
Web/GTM (Phase 4): Include at least 2 Web events and at least 2 GTM events per journey (e.g., Web_Session_Started, Page_View, Tag_Manager_Event, CTA_Click) before or around first CRM interaction.
Phase 4 Parallel Events: Add 3-6 parallel/back-office/mid-office events across SAP, Salesforce, CXone, and/or ServiceNow (e.g., Parallel_*, MidOffice_*, BackOffice_*) with overlapping or near-overlapping timestamps and optional dataset_phase="Phase_4".
Timestamps: Ensure events follow a logical chronological order with realistic time gaps between platform events.

Output Format:
Return the data as a single JSON Array of objects. Each object should represent one complete customer journey.

Diverse Scenarios (generate a mix of these):
1. Order/Shipping Issues (delayed delivery, wrong item, delivery failure)
2. Billing/Payment Disputes (invoice mismatch, unexpected charges, refund requests)
3. Technical Support (system failures, integration issues, performance problems)
4. Account Management (upgrades, downgrades, tier changes, contract issues)
5. Product/Service Requests (feature requests, custom solutions, urgent needs)
6. Complaints & Escalations (service failures, quality issues, escalation procedures)
7. Subscription Management (renewal issues, cancellation, modifications)
8. Integration Failures (SAP sync problems, data inconsistencies, sync errors)
9. Access & Permission Issues (system access problems, role conflicts)
10. Compliance & Regulatory (audit requests, data export, policy violations)

MANDATORY Instructions:
- Generate {journeys_per_batch} COMPLETELY DIFFERENT customer journeys
- Use the provided customer_id list - each journey gets ONE unique customer_id from the list
- ENSURE EVERY customer_id in this batch is UNIQUE (no repeats)
- ENSURE EVERY contact_id in this batch is UNIQUE (8-digit numbers, no repeats)
- ENSURE EVERY KUNNR in this batch is UNIQUE (no repeats)
- Vary the customers' industries, company sizes, and geographic regions
- Vary customer names, emails, and company names across all journeys
- PHASE 4: Each journey should include rich multi-step progression (typically 18+ total events across platforms) including explicit parallel operational events during active issue handling.
- YOU MUST CREATE a combination of CXone and all 3 platforms (SAP, Salesforce, ServiceNow) in each journey
- Focus on creating realistic and coherent narratives that could plausibly occur in a real customer journey
- Ensure timestamps are realistic and in chronological order within each journey
- Only keep the fields mentioned in the examples. Do not add extra fields.

Examples of the desired structure (for reference only, do not replicate):
{sample_customer_journey_data1}
{sample_customer_journey_data2}
"""
    
    return prompt

# Default prompt for backward compatibility
prompt1 = generate_prompt(batch_num=1, journeys_per_batch=5)
