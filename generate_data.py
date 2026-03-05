from prompt import generate_prompt
import boto3
import json
import time
import os
from datetime import datetime
from botocore.config import Config

def generate_synthetic_data(batch_num=1, journeys_per_batch=5):
    """
    function for generating customer journey data using AWS Bedrock and the provided prompt.
    Uses batch-specific ID ranges for unique customer/contact IDs.
    """
    # Get dynamic prompt for this batch
    from prompt import generate_prompt
    prompt_text = generate_prompt(batch_num=batch_num, journeys_per_batch=journeys_per_batch)
    
    # Configure client with extended timeout
    config = Config(read_timeout=300)  # 5 minutes read timeout
    client = boto3.client('bedrock-runtime', config=config)

    INFERENCE_PROFILE = "arn:aws:bedrock:us-west-2:934137132601:inference-profile/us.anthropic.claude-sonnet-4-5-20250929-v1:0"

    try:
        print(f"\n[INFO] Calling AWS Bedrock API for Batch {batch_num}...")
        body = json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 20000,
            "temperature": 0.2,
            "messages": [
                {
                    "role": "user",
                    "content": [{"type": "text", "text": prompt_text}],
                }
            ]
        })
        
        response = client.invoke_model(
            modelId=INFERENCE_PROFILE,
            body=body,
            contentType="application/json",
        )

        response_body = response["body"].read().decode("utf-8")
        print(f"\n[DEBUG] Raw response body: {response_body[:500]}")
        
        response_json = json.loads(response_body)
        
        if "content" not in response_json or len(response_json["content"]) == 0:
            print("[ERROR] No content in Bedrock response")
            print(f"Response JSON: {response_json}")
            return None
        
        workflow_text = response_json["content"][0]["text"]
        print("\nExtracted workflow text:")
        print(f"Length: {len(workflow_text)}")
        print(f"First 200 chars: {workflow_text[:200]}")
        
        if not workflow_text or workflow_text.strip() == "":
            print("\n⚠ WARNING: Received empty response from Claude")
            return None
        
        # Clean markdown formatting
        cleaned_text = workflow_text.strip()
        
        # Remove markdown headers (lines starting with #)
        lines = cleaned_text.split('\n')
        cleaned_lines = [line for line in lines if not line.strip().startswith('#')]
        cleaned_text = '\n'.join(cleaned_lines).strip()
        
        # Remove code fence markers
        if cleaned_text.startswith('```json'):
            cleaned_text = cleaned_text[7:]
        elif cleaned_text.startswith('```'):
            cleaned_text = cleaned_text[3:]
        if cleaned_text.endswith('```'):
            cleaned_text = cleaned_text[:-3]
        cleaned_text = cleaned_text.strip()

        print("\nCleaned Workflow Text (first 300 chars):")
        print(cleaned_text[:300])
        
        # Parse extracted workflow data
        extracted_data = json.loads(cleaned_text)
        print("[INFO] Successfully generated data")
        return extracted_data
        
    except json.JSONDecodeError as e:
        print(f"[ERROR] JSON Decode Error during Bedrock invocation: {e}")
        print(f"[ERROR] Could not parse response as JSON")
        return None
    except Exception as e:
        print(f"[ERROR] Exception during Bedrock invocation: {e}")
        import traceback
        traceback.print_exc()
        return None 


def save_json_objects_to_files(data):
    """
    Save each JSON object from the data to separate files in journey_json folder.
    Handles both list of objects and single object.
    """
    import os
    
    folder_path = "journey_json"
    
    # Create folder if it doesn't exist
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    # Handle different data structures
    if isinstance(data, list):
        objects = data
    elif isinstance(data, dict):
        # If it's a dict with a key containing a list, use that
        if "customer_journeys" in data:
            objects = data["customer_journeys"]
        elif "journeys" in data:
            objects = data["journeys"]
        else:
            objects = [data]
    else:
        objects = [data]
    
    # Save each object to a separate file
    file_count = 0
    for idx, obj in enumerate(objects, 1):
        filename = os.path.join(folder_path, f"journey_{idx}.json")
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
        print(f"✓ Saved: {filename}")
        file_count += 1
    
    print(f"\n✓ Successfully saved {file_count} JSON objects to separate files.")
def batch_generate_journeys(num_batches=6, journeys_per_batch=5, delay_between_calls=5):
    """
    Generate multiple batches of customer journeys.
    
    Args:
        num_batches: Number of batches to generate (default: 6)
        journeys_per_batch: Number of journeys per batch (default: 5)
        delay_between_calls: Delay in seconds between API calls
    """
    journey_counter = 0
    log_file = "batch_generation_log.txt"
    start_time = datetime.now()
    
    # Clear log file
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write("")
    
    def log(message):
        """Log to both console and file."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {message}"
        print(log_message)
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(log_message + "\n")
    
    log(f"\n{'='*60}")
    log(f"BATCH JOURNEY GENERATION STARTED")
    log(f"Configuration: {num_batches} batches × {journeys_per_batch} journeys = {num_batches * journeys_per_batch} total")
    log(f"{'='*60}\n")
    
    total_saved = 0
    
    for batch_num in range(1, num_batches + 1):
        log(f"\n{'='*60}")
        log(f"BATCH {batch_num}/{num_batches}")
        log(f"{'='*60}")
        
        # Generate journeys
        log(f"Calling AWS Bedrock API...")
        synthetic_data = generate_synthetic_data(batch_num=batch_num, journeys_per_batch=journeys_per_batch)
        
        if not synthetic_data:
            log(f"[ERROR] Failed to generate data for batch {batch_num}")
            continue
        
        # Handle different data structures
        if isinstance(synthetic_data, list):
            journeys = synthetic_data
        elif isinstance(synthetic_data, dict):
            if "customer_journeys" in synthetic_data:
                journeys = synthetic_data["customer_journeys"]
            elif "journeys" in synthetic_data:
                journeys = synthetic_data["journeys"]
            else:
                journeys = [synthetic_data]
        else:
            journeys = [synthetic_data]
        
        # Save each journey
        log(f"Received {len(journeys)} journeys. Saving to files...")
        folder_path = "journey_json"
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        
        for idx, journey in enumerate(journeys, 1):
            journey_counter += 1
            formatted_num = str(journey_counter).zfill(3)
            filename = os.path.join(folder_path, f"journey_{formatted_num}.json")
            
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(journey, f, indent=2, ensure_ascii=False)
                log(f"   ✓ journey_{formatted_num}.json")
                total_saved += 1
            except Exception as e:
                log(f"   [ERROR] Failed to save journey_{formatted_num}.json: {e}")
        
        log(f"Batch {batch_num} complete: {len(journeys)} journeys saved")
        
        # Add delay between batches (except after last batch)
        if batch_num < num_batches:
            log(f"\nWaiting {delay_between_calls} seconds before next batch...")
            time.sleep(delay_between_calls)
    
    # Summary
    elapsed_time = datetime.now() - start_time
    log(f"\n{'='*60}")
    log(f"BATCH GENERATION COMPLETE")
    log(f"Total journeys saved: {total_saved}/{num_batches * journeys_per_batch}")
    log(f"Total time elapsed: {elapsed_time}")
    log(f"Output folder: journey_json/")
    log(f"{'='*60}\n")
    
    return total_saved


def main():
    """Run batch generation of customer journeys."""
    # Generate 30 batches of 5 journeys each (150 total)
    batch_generate_journeys(num_batches=30, journeys_per_batch=5, delay_between_calls=5)


if __name__ == "__main__":
    main()