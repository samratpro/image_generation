import os
import json
import time
import requests
import uuid
from pathlib import Path

# Configuration
RUNWARE_API_KEY = "cMZUeX2k9uM4IatQpVBLPQb5sjxxJ4ik"
API_URL = "https://api.runware.ai/v1"

def generate_test_image(prompt, output_path, width=1024, height=1024):
    """Generate a single test image using Runware API"""
    headers = {
        "Authorization": f"Bearer {RUNWARE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Runware API expects an array of task objects
    task = {
        "taskType": "imageInference",
        "taskUUID": str(uuid.uuid4()),  # Must be a valid UUIDv4
        "positivePrompt": prompt,
        "negativePrompt": "text, logo, watermark, signature, phone number, email, address, screenshot, deformed hands, deformed objects, artifacts, blurry, low quality, cartoon, anime, drawing",
        "width": width,
        "height": height,
        "model": "runware:101@1",
        "steps": 30,
        "CFGScale": 7.5,
        "outputFormat": "JPG",
        "outputType": "base64Data",
        "numberResults": 1
    }
    
    try:
        print(f"Sending request to Runware API...")
        print(f"Prompt: {prompt[:80]}...")
        
        response = requests.post(API_URL, headers=headers, json=[task], timeout=120)
        
        print(f"Response status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"Error response: {response.text}")
            return False
        
        response.raise_for_status()
        result = response.json()
        
        print(f"Response received: {type(result)}")
        
        # Debug: print response structure
        if isinstance(result, dict):
            print(f"Response is dict with keys: {result.keys()}")
            if 'data' in result:
                print(f"Data field contains {len(result['data'])} items")
        elif isinstance(result, list):
            print(f"Response is list with {len(result)} items")
            if len(result) > 0:
                print(f"First item keys: {result[0].keys()}")
        
        # Save image from base64
        # Try both possible response formats
        image_data = None
        
        if isinstance(result, dict) and 'data' in result and len(result['data']) > 0:
            # Format: {"data": [{"imageBase64Data": "..."}]}
            image_data = result['data'][0].get('imageBase64Data', '')
        elif isinstance(result, list) and len(result) > 0:
            # Format: [{"imageBase64Data": "..."}]
            image_data = result[0].get('imageBase64Data', '')
        
        if image_data:
            import base64
            with open(output_path, "wb") as f:
                f.write(base64.b64decode(image_data))
            print(f"✓ Image saved successfully: {output_path}")
            return True
        else:
            print(f"No image data found in response")
            print(f"Full response: {json.dumps(result, indent=2)[:500]}...")
        
        return False
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Test with just 3 images"""
    print("="*60)
    print("RUNWARE API TEST - Generating 3 sample images")
    print("="*60)
    
    # Create test folder
    test_folder = Path.cwd() / "test_output"
    test_folder.mkdir(exist_ok=True)
    print(f"\nOutput folder: {test_folder}\n")
    
    # Test prompts
    test_prompts = [
        ("before_test.jpg", "Photorealistic image of an old worn-out hardwood floor with scratches, stains and dull finish in a residential room, natural daylight from windows, professional photography, 8k quality, no text or logos"),
        ("after_test.jpg", "Photorealistic image of beautifully restored hardwood floor with glossy finish and perfect shine in a residential room, natural daylight from windows, professional photography, 8k quality, no text or logos"),
        ("intervention_test.jpg", "Photorealistic image of professional floor installer measuring and marking floor surface, natural lighting, realistic hands and tools, no text or logos")
    ]
    
    success_count = 0
    
    for i, (filename, prompt) in enumerate(test_prompts, 1):
        print(f"\n[{i}/3] Generating: {filename}")
        print("-" * 60)
        
        output_path = test_folder / filename
        
        if generate_test_image(prompt, output_path):
            success_count += 1
        
        if i < len(test_prompts):
            print("\nWaiting 3 seconds before next request...")
            time.sleep(3)
    
    print("\n" + "="*60)
    print(f"TEST COMPLETE: {success_count}/{len(test_prompts)} images generated successfully")
    print("="*60)
    
    if success_count == len(test_prompts):
        print("\n✓ API is working correctly!")
        print(f"Check the images in: {test_folder}")
        print("\nYou can now run the full generation script with confidence.")
    else:
        print("\n✗ Some images failed to generate.")
        print("Please check the error messages above and verify:")
        print("  1. API key is correct")
        print("  2. You have sufficient credits")
        print("  3. Network connection is stable")


if __name__ == "__main__":
    main()
