from sample_json.sample_clean_json1 import sample_clean_customer_journey_data1
from sample_json.sample_clean_json2 import sample_clean_customer_journey_data2
from sample_json.sample_dirty_json1 import sample_dirty_customer_journey_data1
from sample_json.sample_dirty_json2 import sample_dirty_customer_journey_data2

def generate_prompt(batch_num=1, journeys_per_batch=5, mode="clean"):
    """
    Generate a dynamic prompt with unique ID ranges for each batch.
    
    Args:
        batch_num: Current batch number (1, 2, 3, ...)
        journeys_per_batch: Number of journeys to generate per batch (default: 5)
    
    Args:
        mode: "clean" for valid data generation, "dirty" for intentionally noisy data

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

    mode = (mode or "clean").strip().lower()
    if mode not in {"clean", "dirty"}:
        raise ValueError("mode must be either 'clean' or 'dirty'")

    data_quality_instruction = (
        "\nData Quality Mode: CLEAN (STRICT PHASE 6)\n"
        "- Every event must be valid and complete.\n"
        "- Do NOT include missing IDs, masked identifiers, duplicate events, or conflicting timestamps.\n"
        "- Clean journeys MUST include customer_profile, identity resolution links, and intent signals in the Phase 6 clean schema.\n"
        "- Do NOT include output_summary.dirty_events in clean mode.\n"
    ) if mode == "clean" else (
        "\nData Quality Mode: DIRTY (CONTROLLED)\n"
        "- Use the dirty reference format exactly as the pattern for dirty journeys.\n"
        "- Include realistic dirty patterns in a small subset of events such as missing IDs, masked IDs, duplicates, incomplete sequences, and out-of-order timestamps.\n"
        "- Include output_summary with dirty_events, and include richer journey/event metadata only when it appears in the dirty references.\n"
    )

    if mode == "clean":
        examples_block = f"""
Clean reference examples for event completeness and natural narratives (do not replicate values):
{sample_clean_customer_journey_data1}
{sample_clean_customer_journey_data2}

Dirty reference examples for Phase 6 key names and top-level object structure (do not copy dirty defects):
{sample_dirty_customer_journey_data1}
{sample_dirty_customer_journey_data2}
"""
    else:
        examples_block = f"""
Dirty reference examples (use these as the schema and style reference, do not replicate values):
{sample_dirty_customer_journey_data1}
{sample_dirty_customer_journey_data2}
"""

    identity_rules_block = """
Identity Stitching Rule (Critical):
- Each customer must have a consistent customerEmail across all platforms within their journey.
- This is the primary key used to stitch the journey together.
- Each event record must contain customer_id, contact_id, customerEmail, and timestamp for identity stitching.
""" if mode == "clean" else """
Identity Stitching Rule (Critical):
- Each dirty journey must still map back to one real customer identity.
- Most events should preserve consistent customer_id, contact_id, and customerEmail.
- A limited subset of events may intentionally omit, mask, or corrupt one or more identity fields if that matches the dirty references.
- The journey must retain enough surviving identifiers across other events to support identity stitching analysis.
"""

    servicenow_constraints_block = """
Schema Constraints for ServiceNow:
You must follow this custom object schema for all ServiceNow ServiceRequest records:

    requestId: UUID format (unique per event).
    customer_id: Format like CUST0001, CUST0002, etc. - MUST be unique for each journey
    contact_id: 8-digit numeric identifier (e.g., 50000000, 50000001) - MUST be unique for each journey
    customerEmail: Primary email (PII) - unique per journey.
    urgencyScore: Number (1-10).
    status: Use a consistent lifecycle per journey (either ["active", "pending", "completed", "failed"] or ["New", "Assigned", "Work_in_Progress", "Resolved"]).
    sys_id: 32-character hex string.
""" if mode == "clean" else """
Schema Constraints for ServiceNow:
You must follow the ServiceNow key style shown in the dirty references.

    requestId: UUID format when present.
    customer_id / contact_id / customerEmail: normally present, but a limited subset may be missing or masked in dirty events.
    urgencyScore: Number (1-10) when the dirty reference event type includes it.
    status: Use a realistic lifecycle consistent with the chosen scenario.
    sys_id: 32-character hex string when present.
"""

    schema_rules_block = f"""
STRICT CLEAN PHASE 6 JSON SHAPE (MUST FOLLOW sample key names exactly):
- Top-level keys MUST be exactly: customer_profile, journey_summary, journey_events
- customer_profile MUST be an object and include: master_id, demographics, account_status, identity_resolution_map
- identity_resolution_map MUST include: customer_id, contact_id, visitor_ids, emails, system_ids
- journey_summary MUST be an object and include: journey_id, overall_declared_intent, overall_inferred_intent, journey_status, description
- journey_events MUST be an array of objects
- Each event object MUST include: event_id, name, platform, timestamp, description, data
- Event object MAY include: declared_intent, inferred_intent, dataset_phase

PHASE 6 CLEAN CONTENT RULES:
- Populate demographic attributes, account status, product subscriptions, segment membership, and relationship tenure in customer_profile.
- Populate identity resolution links that connect customer profile IDs to event-level identifiers across platforms.
- Include declared intent signals where explicitly captured (e.g., IVR choice, form reason, chatbot classification).
- Include inferred intent signals where behavior implies intent (e.g., repeated contacts, self-service drop-offs, sequence patterns).
- Keep all identifiers complete and valid in clean mode; no nulls, masking, duplicates, or intentionally corrupted fields.
- Keep timestamp ordering logical and complete event sequences from start to resolution.

KEY LOCKDOWN RULES FOR CLEAN MODE:
- Do not include output_summary or dirty_events in clean mode.
- Keep exact key casing used in the sample files.
- Never rename canonical keys.

Do not use these clean-mode keys/shapes:
- events, eventId, eventType, eventDetails
- top-level customer as plain string
- plain-string journey_summary

Use the sample files above as schema/style guides: clean samples for narrative/event quality and dirty samples for Phase 6 key structure without dirty defects.
""" if mode == "clean" else f"""
STRICT DIRTY JSON SHAPE (MUST MATCH the dirty reference files):
- Follow the dirty reference structure exactly.
- Dirty journeys may include top-level keys such as customer_profile, journey_summary as an object, journey_events, and output_summary.
- Dirty event objects must include event_id and may include description, declared_intent, inferred_intent, and data.
- Dirty journeys must still remain coherent and traceable to a single customer.

DIRTY MODE RULES:
- Use the dirty reference files as the source of truth for key names and nesting.
- Keep dirty patterns realistic and limited to a minority of events, not the entire journey.
- Include output_summary.dirty_events explaining each intentionally dirty event.
- Preserve enough linkage for identity stitching analysis across systems.

Use the dirty reference files above as the only schema example.
"""
    
    prompt = f"""
Role: 
- You are a Senior Data Scientist and AI Engineer. 
- Your task is to generate synthetic customer journey data for a Proof of Concept (PoC).

Objective: 
- Generate {journeys_per_batch} UNIQUE customer journeys with diverse scenarios (Batch {batch_num}).
- Each journey must consist of GRANULAR interconnected events across different platforms: CXone (Chat Transcripts) and combination of [SAP (ERP), CRM (Salesforce), and ServiceNow (ITSM)].
- PHASE 4: Include multiple events per platform showing state transitions, parallel operational steps, and business process flows (e.g., Web data, Tag manager events, Salesforce: Lead → Opportunity → Won; SAP: Order Created → Status Changes; ServiceNow: Incident lifecycle).
{data_quality_instruction}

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

{identity_rules_block}

{servicenow_constraints_block}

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

{schema_rules_block}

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
- Use the exact key format used in the selected reference files for the active mode. Do not invent alternate key shapes.
- event_id is mandatory for every event in both clean and dirty generation.
- When generating clean and dirty versions of the same journey, keep event_id values identical between the two versions for corresponding events.
- For clean mode, follow the clean reference files only.
- For dirty mode, follow the dirty reference files only.
{examples_block}
"""
    
    return prompt

# Default prompt for backward compatibility
prompt1 = generate_prompt(batch_num=1, journeys_per_batch=5, mode="clean")
