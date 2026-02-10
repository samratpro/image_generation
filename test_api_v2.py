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
        
        # Save image from base64
        image_data = None
        
        if isinstance(result, dict) and 'data' in result and len(result['data']) > 0:
            image_data = result['data'][0].get('imageBase64Data', '')
        elif isinstance(result, list) and len(result) > 0:
            image_data = result[0].get('imageBase64Data', '')
        
        if image_data:
            import base64
            with open(output_path, "wb") as f:
                f.write(base64.b64decode(image_data))
            print(f"✓ Image saved successfully: {output_path}")
            return True
        else:
            print(f"No image data found in response")
        
        return False
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Test with 5 images from different categories"""
    print("="*60)
    print("RUNWARE API TEST - Multi-Trade Services")
    print("Testing 5 different service categories")
    print("="*60)
    
    # Create test folder
    test_folder = Path.cwd() / "test_output_v2"
    test_folder.mkdir(exist_ok=True)
    print(f"\nOutput folder: {test_folder}\n")
    
    # Test prompts from different categories
    test_prompts = [
        ("plomberie_test.jpg", "Photorealistic image of professional plumber installing new radiator heating system in residential room, natural lighting, realistic hands and tools, no text or logos"),
        ("electricite_test.jpg", "Photorealistic image of electrician installing new electrical panel, professional installation, natural lighting, realistic wiring, no text or logos"),
        ("vitrerie_test.jpg", "Photorealistic image of professional glazier installing new window pane, precise work, natural lighting, realistic hands, no text or logos"),
        ("couverture_test.jpg", "Photorealistic image of roofer replacing damaged roof tiles, professional work on pitched roof, natural lighting, no text or logos"),
        ("paysagisme_test.jpg", "Photorealistic image of professional gardener mowing lawn with commercial mower, outdoor setting, natural sunlight, no text or logos")
    ]
    
    success_count = 0
    
    for i, (filename, prompt) in enumerate(test_prompts, 1):
        print(f"\n[{i}/5] Generating: {filename}")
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
        print("\nCategories tested:")
        print("  ✓ Plumbing & Heating")
        print("  ✓ Electrical")
        print("  ✓ Glazing")
        print("  ✓ Roofing")
        print("  ✓ Landscaping")
        print("\nYou can now run: python generate_images_v2.py")
    else:
        print("\n✗ Some images failed to generate.")
        print("Please check the error messages above.")


if __name__ == "__main__":
    main()
