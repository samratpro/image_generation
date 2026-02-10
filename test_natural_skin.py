import os
import json
import time
import requests
import uuid
from pathlib import Path

# Configuration
RUNWARE_API_KEY = "cMZUeX2k9uM4IatQpVBLPQb5sjxxJ4ik"
API_URL = "https://api.runware.ai/v1"

def generate_test_image(prompt, output_path, width=640, height=640):
    """Generate a single test image using Runware API"""
    headers = {
        "Authorization": f"Bearer {RUNWARE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Runware API expects an array of task objects
    task = {
        "taskType": "imageInference",
        "taskUUID": str(uuid.uuid4()),
        "positivePrompt": prompt,
        # Updated negative prompt to avoid sharp/perfect skin
        "negativePrompt": "text, logo, watermark, signature, phone number, email, address, screenshot, deformed hands, deformed objects, artifacts, blurry, low quality, cartoon, anime, drawing, staged, posed, studio lighting, perfect skin, airbrushed, retouched, smooth skin, polished, glamour, beauty filter, sharp skin, plastic skin, doll-like",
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
        print(f"Prompt: {prompt[:100]}...")
        
        response = requests.post(API_URL, headers=headers, json=[task], timeout=120)
        
        print(f"Response status: {response.status_code}")
        
        if response.status_code != 200:
            print(f"Error: {response.text}")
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
            
            file_size = os.path.getsize(output_path)
            print(f"✓ Saved: {output_path.name} ({file_size / 1024:.1f} KB)")
            return True
        
        return False
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    """Test with natural skin texture prompts"""
    print("="*70)
    print("NATURAL SKIN TEXTURE TEST")
    print("Testing softer, more natural skin appearance")
    print("="*70)
    
    # Create test folder
    test_folder = Path.cwd() / "test_natural_skin"
    test_folder.mkdir(exist_ok=True)
    print(f"\nOutput: {test_folder}\n")
    
    # Prompts with natural skin texture keywords
    test_prompts = [
        ("plomberie_soft_skin.jpg", "Natural documentary photo of plumber working on radiator installation, casual work pose, natural skin texture, ambient room lighting, real construction environment, candid moment, unretouched, no text"),
        ("electricite_soft_skin.jpg", "Documentary photo of electrician at electrical panel, natural stance, natural skin texture, ambient room light, real repair work, candid moment, unretouched, no text"),
        ("paysagisme_soft_skin.jpg", "Documentary photo of lawn mowing, gardener with commercial mower naturally, natural skin texture, outdoor sunlight, real maintenance work, candid moment, unretouched, no text")
    ]
    
    success_count = 0
    
    for i, (filename, prompt) in enumerate(test_prompts, 1):
        print(f"\n[{i}/3] {filename}")
        print("-" * 70)
        
        output_path = test_folder / filename
        
        if generate_test_image(prompt, output_path):
            success_count += 1
        
        if i < len(test_prompts):
            print("\nWaiting 3 seconds...")
            time.sleep(3)
    
    print("\n" + "="*70)
    print(f"COMPLETE: {success_count}/3 images with natural skin texture")
    print("="*70)
    
    if success_count == 3:
        print("\n✓ Natural skin texture prompts working!")
        print(f"Check images in: {test_folder}")
        print("\nSkin should look:")
        print("  ✓ Softer and more natural")
        print("  ✓ Less sharp/perfect")
        print("  ✓ More realistic texture")
        print("  ✓ Unretouched appearance")
    else:
        print("\n✗ Some images failed.")


if __name__ == "__main__":
    main()
