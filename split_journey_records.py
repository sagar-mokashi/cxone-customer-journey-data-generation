import json
import os
import shutil
from datetime import datetime
from pathlib import Path

def convert_timestamp_to_safe_filename(timestamp_str):
    """
    Convert ISO 8601 timestamp to safe filename format.
    Example: 2026-03-03T10:05:00Z -> 20260303_100500
    """
    try:
        # Parse ISO 8601 format
        dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
        # Format as YYYYMMDD_HHMMSS
        return dt.strftime('%Y%m%d_%H%M%S')
    except Exception as e:
        print(f"[WARNING] Could not parse timestamp {timestamp_str}: {e}")
        return timestamp_str.replace(':', '-').replace('T', '_')


def split_journey_records():
    """
    Read all journey JSON files from journey_json folder.
    For each journey, extract individual event records and save them to a single JSON file.
    Output: individual_records.json containing all event records as an array.
    """
    
    journey_folder = "journey_json"
    output_folder = "journey_json"
    output_file = os.path.join(output_folder, "individual_records.json")
    
    # Create output folder if needed
    os.makedirs(output_folder, exist_ok=True)
    print(f"✓ Output folder: {output_folder}")
    
    # Get all journey JSON files
    journey_files = [f for f in os.listdir(journey_folder) if f.endswith('.json') and f.startswith('journey_')]
    journey_files.sort()
    
    if not journey_files:
        print("[ERROR] No journey JSON files found in journey_json folder")
        return
    
    all_records = []
    total_records = 0
    
    # Process each journey file
    for journey_file in journey_files:
        journey_path = os.path.join(journey_folder, journey_file)
        
        try:
            with open(journey_path, 'r', encoding='utf-8') as f:
                journey_data = json.load(f)
            
            # Extract journey metadata
            customer_name = journey_data.get('customer', 'Unknown')
            journey_summary = journey_data.get('journey_summary', '')
            journey_events = journey_data.get('journey_events', [])
            
            print(f"\n📄 Processing: {journey_file}")
            print(f"   Customer: {customer_name}")
            print(f"   Events: {len(journey_events)}")
            
            # Process each event
            for event_idx, event in enumerate(journey_events, 1):
                platform = event.get('platform', 'Unknown')
                timestamp = event.get('timestamp', '')
                event_data = event.get('data', {})
                customer_id = event_data.get('customer_id', 'unknown')
                
                # Convert timestamp to safe filename format
                timestamp_safe = convert_timestamp_to_safe_filename(timestamp)
                
                # # Create filename: platform_customer_id_timestamp.json
                # filename = f"{platform}_{customer_id}_{timestamp_safe}.json"
                # output_path = os.path.join(output_folder, filename)
                # 
                # # Save only the event data
                # with open(output_path, 'w', encoding='utf-8') as f:
                #     json.dump(event, f, indent=2, ensure_ascii=False)
                # 
                # print(f"   ✓ {filename}")
                
                # Add event to records list
                all_records.append(event)
                total_records += 1
        
        except json.JSONDecodeError as e:
            print(f"[ERROR] Invalid JSON in {journey_file}: {e}")
        except Exception as e:
            print(f"[ERROR] Error processing {journey_file}: {e}")
    
    # Save all records to a single JSON file
    print(f"\n💾 Saving all {total_records} records to single JSON file...")
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_records, f, indent=2, ensure_ascii=False)
        print(f"✓ Successfully saved: {output_file}")
    except Exception as e:
        print(f"[ERROR] Failed to save {output_file}: {e}")
    
    print(f"\n{'='*60}")
    print(f"✓ Successfully extracted {total_records} records")
    print(f"✓ Output file: {output_file}")
    print(f"{'='*60}")


def main():
    print("🔄 Starting Journey Record Splitter")
    print("="*60)
    split_journey_records()


if __name__ == "__main__":
    main()
