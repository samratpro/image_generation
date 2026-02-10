import os
import json
import time
import requests
import uuid
from pathlib import Path
import base64

# Configuration
RUNWARE_API_KEY = "cMZUeX2k9uM4IatQpVBLPQb5sjxxJ4ik"
API_URL = "https://api.runware.ai/v1"

def generate_with_model(prompt, output_path, model_name, width=640, height=640):
    """Generate image with specific model"""
    headers = {
        "Authorization": f"Bearer {RUNWARE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    task = {
        "taskType": "imageInference",
        "taskUUID": str(uuid.uuid4()),
        "positivePrompt": prompt,
        "negativePrompt": "text, logo, watermark, signature, phone number, email, address, screenshot, deformed hands, deformed objects, artifacts, blurry, low quality, cartoon, anime, drawing, staged, posed, studio lighting, perfect skin, airbrushed, retouched, smooth skin, polished, glamour, beauty filter, sharp skin, plastic skin, doll-like",
        "width": width,
        "height": height,
        "model": model_name,
        "steps": 30,
        "CFGScale": 7.5,
        "outputFormat": "JPG",
        "outputType": "base64Data",
        "numberResults": 1
    }
    
    try:
        print(f"  Model: {model_name}")
        
        response = requests.post(API_URL, headers=headers, json=[task], timeout=120)
        
        if response.status_code != 200:
            print(f"  ✗ Error {response.status_code}: {response.text[:200]}")
            return False
        
        result = response.json()
        
        # Save image from base64
        image_data = None
        
        if isinstance(result, dict) and 'data' in result and len(result['data']) > 0:
            image_data = result['data'][0].get('imageBase64Data', '')
        elif isinstance(result, list) and len(result) > 0:
            image_data = result[0].get('imageBase64Data', '')
        
        if image_data:
            with open(output_path, "wb") as f:
                f.write(base64.b64decode(image_data))
            
            file_size = os.path.getsize(output_path)
            print(f"  ✓ Success ({file_size / 1024:.1f} KB)")
            return True
        
        print(f"  ✗ No image data in response")
        return False
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def main():
    """Test different Runware models for natural photography"""
    print("="*70)
    print("MODEL COMPARISON TEST")
    print("Testing different models for natural, realistic images")
    print("="*70)
    
    # Create test folder
    test_folder = Path.cwd() / "test_models"
    test_folder.mkdir(exist_ok=True)
    print(f"\nOutput: {test_folder}\n")
    
    # Test prompt - natural documentary style
    test_prompt = "Natural documentary photo of plumber working on radiator installation, casual work pose, natural skin texture, ambient room lighting, real construction environment, candid moment, unretouched, no text"
    
    # Runware models to test (based on common Stable Diffusion models)
    models_to_test = [
        ("runware:101@1", "Current model - Photorealistic"),
        ("runware:100@1", "Alternative photorealistic"),
        ("civitai:4201@130072", "Realistic Vision - Natural photos"),
        ("civitai:4384@128713", "DreamShaper - Versatile realistic"),
        ("civitai:25694@143906", "epiCRealism - Natural realism"),
        ("civitai:6424@501240", "Juggernaut - Photorealistic"),
    ]
    
    results = []
    
    for i, (model, description) in enumerate(models_to_test, 1):
        print(f"\n[{i}/{len(models_to_test)}] {description}")
        print("-" * 70)
        
        filename = f"model_{i}_{model.replace(':', '_').replace('@', '_').replace('/', '_')}.jpg"
        output_path = test_folder / filename
        
        success = generate_with_model(test_prompt, output_path, model)
        results.append((model, description, success))
        
        if i < len(models_to_test):
            print("\nWaiting 3 seconds...")
            time.sleep(3)
    
    # Summary
    print("\n" + "="*70)
    print("RESULTS SUMMARY")
    print("="*70)
    
    for model, description, success in results:
        status = "✓" if success else "✗"
        print(f"{status} {description}")
        print(f"   Model: {model}")
    
    successful = sum(1 for _, _, s in results if s)
    print(f"\n{successful}/{len(models_to_test)} models worked")
    
    if successful > 0:
        print(f"\nCheck images in: {test_folder}")
        print("\nCompare the images to see which model produces:")
        print("  - Most natural skin texture")
        print("  - Most realistic lighting")
        print("  - Most authentic work environment")
        print("  - Best documentary feel")
        print("\nUpdate generate_images_v2.py line 249 with the best model!")


if __name__ == "__main__":
    main()
