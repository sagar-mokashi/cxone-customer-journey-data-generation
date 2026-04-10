import argparse
import json
import os
import random
from copy import deepcopy
from datetime import datetime, timedelta


MUTATIONS = [
    "missing_customer_id",
    "missing_contact_id",
    "missing_session_id",
    "missing_customer_email",
    "masked_identifier",
    "missing_cross_system_key",
    "duplicate_event",
    "incomplete_event_sequence",
    "out_of_order_timestamps",
]


def _first_non_empty(values):
    for value in values:
        if value is None:
            continue
        if isinstance(value, str) and not value.strip():
            continue
        return value
    return None


def _extract_identity_from_events(events):
    customer_ids = []
    contact_ids = []
    emails = []
    visitor_ids = []

    for event in events:
        data = event.get("data", {}) if isinstance(event, dict) else {}
        customer_ids.append(data.get("customer_id"))
        contact_ids.append(data.get("contact_id"))
        emails.append(data.get("customerEmail"))
        emails.append(data.get("customer_email"))
        visitor_ids.append(data.get("visitor_id"))

    customer_id = _first_non_empty(customer_ids)
    contact_id = _first_non_empty(contact_ids)
    email = _first_non_empty(emails)
    unique_visitor_ids = [v for v in dict.fromkeys(visitor_ids) if isinstance(v, str) and v.strip()]

    return {
        "customer_id": customer_id,
        "contact_id": contact_id,
        "email": email,
        "visitor_ids": unique_visitor_ids,
    }


def ensure_dirty_profile_and_summary(journey, dirty_events_meta):
    """Ensure dirty output keeps profile details and has object-style journey_summary."""
    events = journey.get("journey_events", [])
    identity = _extract_identity_from_events(events)

    # Preserve full customer profile from clean input whenever present.
    existing_profile = journey.get("customer_profile")
    if not isinstance(existing_profile, dict):
        customer_name = journey.get("customer") or "Unknown Customer"
        base_customer_id = identity["customer_id"] or "CUST-UNKNOWN"
        journey_id_suffix = str(base_customer_id).replace(" ", "_")
        existing_profile = {
            "master_id": f"CUST-GLOBAL-{journey_id_suffix}",
            "demographics": {
                "name": customer_name,
            },
            "identity_resolution_map": {
                "customer_id": identity["customer_id"],
                "contact_id": identity["contact_id"],
                "visitor_ids": identity["visitor_ids"],
                "emails": [identity["email"]] if identity["email"] else [],
            },
        }
    journey["customer_profile"] = existing_profile

    original_summary = journey.get("journey_summary")
    if isinstance(original_summary, dict):
        summary_obj = deepcopy(original_summary)
    else:
        base_customer_id = identity["customer_id"] or "CUST-UNKNOWN"
        journey_id_suffix = str(base_customer_id).replace(" ", "_")
        summary_obj = {
            "journey_id": f"JRN-DIRTY-{journey_id_suffix}",
            "description": str(original_summary or "Generated dirty journey summary."),
        }

    summary_obj["journey_status"] = "Completed_with_Friction" if dirty_events_meta else "Completed"
    journey["journey_summary"] = summary_obj

    # Dirty references use profile + summary objects, so remove clean-only top-level customer.
    journey.pop("customer", None)


def summarize_intents(journey):
    events = journey.get("journey_events", [])
    declared = []
    inferred = []

    def build_logic(event):
        data = event.get("data", {}) if isinstance(event, dict) else {}
        event_action = data.get("event_action")
        event_object = data.get("event_object")
        if event_action and event_object:
            return f"{event_action} action on {event_object}"
        if data.get("summary"):
            return str(data.get("summary"))[:120]
        if data.get("work_note"):
            return str(data.get("work_note"))[:120]
        if event.get("description"):
            return str(event.get("description"))
        return "Derived from event context."

    seen_declared = set()
    seen_inferred = set()

    for event in events:
        if not isinstance(event, dict):
            continue
        event_id = event.get("event_id")
        d = event.get("declared_intent")
        i = event.get("inferred_intent")
        if isinstance(d, str) and d.strip():
            intent_label = d.strip()
            key = (event_id, intent_label)
            if key not in seen_declared:
                seen_declared.add(key)
                declared.append({
                    "event_id": event_id,
                    "intent_label": intent_label,
                    "logic": build_logic(event),
                })
        if isinstance(i, str) and i.strip():
            intent_label = i.strip()
            key = (event_id, intent_label)
            if key not in seen_inferred:
                seen_inferred.add(key)
                inferred.append({
                    "event_id": event_id,
                    "intent_label": intent_label,
                    "logic": build_logic(event),
                })

    return {
        "declared_intents": declared,
        "inferred_intents": inferred,
    }


def read_json(file_path):
    # Be BOM-tolerant for Windows-written JSON files.
    with open(file_path, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def write_json(file_path, payload):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


def shift_timestamp_one_second(ts):
    if not ts:
        return ts
    try:
        if ts.endswith("Z"):
            dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            dt = dt + timedelta(seconds=1)
            return dt.isoformat().replace("+00:00", "Z")
        dt = datetime.fromisoformat(ts)
        dt = dt + timedelta(seconds=1)
        return dt.isoformat()
    except Exception:
        return ts


def mutate_event(event, mutation):
    data = event.setdefault("data", {})
    event_id = event.get("event_id", "UNKNOWN_EVENT")

    if mutation == "missing_customer_id":
        data["customer_id"] = None
        return {
            "event_id": event_id,
            "reason_dirty": "Missing customer_id in payload.",
            "missing_fields": ["customer_id"],
        }

    if mutation == "missing_contact_id":
        data["contact_id"] = None
        return {
            "event_id": event_id,
            "reason_dirty": "Missing contact_id in payload.",
            "missing_fields": ["contact_id"],
        }

    if mutation == "missing_session_id":
        if "session_id" in data:
            data["session_id"] = None
        elif "transcript_id" in data:
            data["transcript_id"] = None
        else:
            data["session_id"] = None
        return {
            "event_id": event_id,
            "reason_dirty": "Missing session/transcript identifier in payload.",
            "missing_fields": ["session_id"],
        }

    if mutation == "missing_customer_email":
        if "customerEmail" in data:
            data["customerEmail"] = None
        else:
            data["customer_email"] = None
        return {
            "event_id": event_id,
            "reason_dirty": "Missing customer email in payload.",
            "missing_fields": ["customerEmail"],
        }

    if mutation == "masked_identifier":
        if "contact_id" in data:
            value = str(data.get("contact_id") or "")
            data["contact_id"] = f"{value[:4]}****" if len(value) >= 4 else "****"
            masked_field = "contact_id"
        elif "customer_id" in data:
            value = str(data.get("customer_id") or "")
            data["customer_id"] = f"{value[:5]}****" if len(value) >= 5 else "****"
            masked_field = "customer_id"
        elif "customerEmail" in data:
            value = str(data.get("customerEmail") or "")
            data["customerEmail"] = value[:2] + "***@***" if "@" in value else "********"
            masked_field = "customerEmail"
        else:
            value = str(data.get("customer_email") or "")
            data["customer_email"] = value[:2] + "***@***" if "@" in value else "********"
            masked_field = "customer_email"
        return {
            "event_id": event_id,
            "reason_dirty": "Identifier masked in payload.",
            "missing_fields": [masked_field],
        }

    if mutation == "missing_cross_system_key":
        removed = []
        for key in ("OppId", "LeadId", "VBELN", "requestId", "incident_number"):
            if key in data:
                data.pop(key, None)
                removed.append(key)
                break
        if not removed:
            if "customerEmail" in data:
                data.pop("customerEmail", None)
                removed = ["customerEmail"]
            elif "customer_email" in data:
                data.pop("customer_email", None)
                removed = ["customer_email"]
            else:
                data["link_key_missing"] = True
                removed = ["cross_system_key"]
        return {
            "event_id": event_id,
            "reason_dirty": "Cross-system linkage key missing.",
            "missing_fields": removed,
        }

    return {
        "event_id": event_id,
        "reason_dirty": "No mutation applied.",
        "missing_fields": [],
    }


def create_dirty_variant(clean_journey, rng, min_dirty=3, max_dirty=6):
    journey = deepcopy(clean_journey)
    events = journey.get("journey_events", [])
    if not events:
        return journey, []

    max_possible = min(max_dirty, len(events))
    min_possible = min(min_dirty, max_possible)
    if min_possible <= 0:
        return journey, []
    target_dirty_count = rng.randint(min_possible, max_possible)

    dirty_events_meta = []
    mutation_pool = []

    def next_mutation():
        nonlocal mutation_pool
        if not mutation_pool:
            mutation_pool = MUTATIONS[:]
            rng.shuffle(mutation_pool)
        return mutation_pool.pop()

    def remove_sequence_event():
        # Prefer removing terminal/resolution-like events to create incomplete journeys.
        terminal_hints = ("resolution", "resolved", "end", "disposition", "acw")
        candidate_indices = []
        for i, evt in enumerate(events):
            name = str(evt.get("name", "")).lower()
            if any(h in name for h in terminal_hints):
                candidate_indices.append(i)

        if not candidate_indices and events:
            candidate_indices = [len(events) - 1]
        if not candidate_indices:
            return None

        remove_idx = rng.choice(candidate_indices)
        removed_event = events.pop(remove_idx)
        removed_event_id = removed_event.get("event_id", f"EVT-{remove_idx+1}")
        return {
            "event_id": removed_event_id,
            "reason_dirty": "Incomplete event sequence: terminal/required event removed.",
            "missing_fields": ["expected_followup_event"],
        }

    def break_timestamp_order(idx):
        if idx <= 0 or idx >= len(events):
            return None
        current = events[idx]
        prev = events[idx - 1]
        prev_ts = prev.get("timestamp")
        if not prev_ts:
            return None
        current["timestamp"] = prev_ts
        return {
            "event_id": current.get("event_id", f"EVT-{idx+1}"),
            "reason_dirty": "Out-of-order timestamp introduced (clock skew/late delivery).",
            "missing_fields": ["chronological_order"],
        }

    attempts = 0
    max_attempts = max(target_dirty_count * 12, 24)

    while len(dirty_events_meta) < target_dirty_count and attempts < max_attempts and events:
        attempts += 1
        idx = rng.randrange(len(events))
        event = events[idx]
        mutation = next_mutation()

        if mutation == "duplicate_event":
            dup = deepcopy(event)
            original_id = event.get("event_id", f"EVT-{idx+1}")
            dup["event_id"] = f"{original_id}-DUP"
            dup["timestamp"] = shift_timestamp_one_second(dup.get("timestamp"))
            insert_at = min(idx + 1, len(events))
            events.insert(insert_at, dup)
            dirty_events_meta.append({
                "event_id": dup["event_id"],
                "reason_dirty": "Duplicate event payload injected.",
                "missing_fields": ["unique_event_id"],
            })
            continue

        if mutation == "incomplete_event_sequence":
            meta = remove_sequence_event()
            if meta:
                dirty_events_meta.append(meta)
            continue

        if mutation == "out_of_order_timestamps":
            meta = break_timestamp_order(idx)
            if meta:
                dirty_events_meta.append(meta)
            continue

        dirty_meta = mutate_event(event, mutation)
        if dirty_meta and dirty_meta.get("reason_dirty") != "No mutation applied.":
            dirty_events_meta.append(dirty_meta)

    output_summary = journey.setdefault("output_summary", {})
    summary_metadata = output_summary.setdefault("summary_metadata", {})
    output_summary["dirty_events"] = dirty_events_meta
    intent_summary = summarize_intents(journey)
    output_summary["declared_intents"] = intent_summary["declared_intents"]
    output_summary["inferred_intents"] = intent_summary["inferred_intents"]
    summary_metadata["total_dirty_events_detected"] = len(dirty_events_meta)
    summary_metadata["total_intents_mapped"] = len(intent_summary["declared_intents"]) + len(intent_summary["inferred_intents"])
    if dirty_events_meta:
        summary_metadata["primary_friction_node"] = dirty_events_meta[0].get("event_id")
    summary_metadata["declared_intents_count"] = len(intent_summary["declared_intents"])
    summary_metadata["inferred_intents_count"] = len(intent_summary["inferred_intents"])

    ensure_dirty_profile_and_summary(journey, dirty_events_meta)

    return journey, dirty_events_meta


def generate_dirty_set(clean_folder, dirty_folder, seed=None, min_dirty=3, max_dirty=6):
    rng = random.Random(seed)

    if not os.path.exists(clean_folder):
        raise FileNotFoundError(f"Clean folder not found: {clean_folder}")

    os.makedirs(dirty_folder, exist_ok=True)

    journey_files = sorted(
        f for f in os.listdir(clean_folder)
        if f.startswith("journey_") and f.endswith(".json")
    )

    if not journey_files:
        print("[WARN] No clean journey files found.")
        return

    manifest = []

    for filename in journey_files:
        src = os.path.join(clean_folder, filename)
        dst = os.path.join(dirty_folder, filename)

        clean_journey = read_json(src)
        dirty_journey, dirty_events = create_dirty_variant(
            clean_journey,
            rng,
            min_dirty=min_dirty,
            max_dirty=max_dirty,
        )
        write_json(dst, dirty_journey)

        manifest.append({
            "file": filename,
            "dirty_events_count": len(dirty_events),
            "dirty_events": dirty_events,
        })
        print(f"✓ Created dirty file: {dst}")

    write_json(os.path.join(dirty_folder, "dirty_manifest.json"), manifest)
    print(f"\n✓ Dirty set complete. Files written to: {dirty_folder}")


def main():
    parser = argparse.ArgumentParser(
        description="Create dirty journey JSON set from clean journey JSON files."
    )
    parser.add_argument(
        "--clean-folder",
        default=os.path.join("journey_json", "set1_clean"),
        help="Folder containing clean journey JSON files.",
    )
    parser.add_argument(
        "--dirty-folder",
        default=os.path.join("journey_json", "set2_dirty"),
        help="Output folder for dirty journey JSON files.",
    )
    parser.add_argument("--seed", type=int, default=None, help="Random seed (omit for varied output each run).")
    parser.add_argument("--min-dirty", type=int, default=3, help="Minimum dirty events per journey.")
    parser.add_argument("--max-dirty", type=int, default=6, help="Maximum dirty events per journey.")

    args = parser.parse_args()

    generate_dirty_set(
        clean_folder=args.clean_folder,
        dirty_folder=args.dirty_folder,
        seed=args.seed,
        min_dirty=args.min_dirty,
        max_dirty=args.max_dirty,
    )


if __name__ == "__main__":
    main()
