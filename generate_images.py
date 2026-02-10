import os
import json
import time
import requests
import uuid
from pathlib import Path

# Configuration
RUNWARE_API_KEY = "cMZUeX2k9uM4IatQpVBLPQb5sjxxJ4ik"
API_URL = "https://api.runware.ai/v1"

# Companies list
COMPANIES = [
    "Optima Standing",
    "FM SERVICES",
    "Monsieur sebastien",
    "Artisan Bertrand",
    "Artisan Robert",
    "Monsieur Louis",
    "Monsieur david",
    "Monsieur mathieu",
    "Artisan paul",
    "Monsieur samuel",
    "Monsieur pierre",
    "Monsieur jacques",
    "Monsieur alexandre",
    "Monsieur patrick",
    "Monsieur laurent"
]

# Image categories and counts
CATEGORIES = {
    "before_after": 40,  # 20 before + 20 after
    "intervention_jobsite": 35,
    "final_result": 15,
    "equipment_process_team": 10
}

# Detailed prompts for each category
PROMPTS = {
    "before": [
        "Photorealistic image of an old worn-out hardwood floor with scratches, stains and dull finish in a residential room, natural daylight from windows, professional photography, 8k quality, no text or logos",
        "Photorealistic image of a damaged commercial tile floor with cracks and discoloration in an office space, natural lighting, realistic textures, no watermarks",
        "Photorealistic image of a dirty carpet with stains and wear patterns in a living room, soft natural light, professional angle, no text",
        "Photorealistic image of an old concrete floor with chips and stains in a garage, overhead lighting, realistic detail, no logos",
        "Photorealistic image of worn laminate flooring with peeling edges in a kitchen, natural window light, professional photography, no text",
        "Photorealistic image of stained marble floor with dull finish in an entrance hall, ambient lighting, high resolution, no watermarks",
        "Photorealistic image of damaged vinyl flooring with tears in a bathroom, natural light, realistic textures, no text or logos",
        "Photorealistic image of old parquet floor with gaps and scratches in a bedroom, soft daylight, professional quality, no watermarks",
        "Photorealistic image of dirty linoleum floor with scuff marks in a commercial kitchen, fluorescent lighting, realistic detail, no text",
        "Photorealistic image of weathered stone floor with stains in a basement, natural light from small windows, professional photography, no logos",
        "Photorealistic image of worn epoxy floor coating with chips in a workshop, overhead lighting, high resolution, no text",
        "Photorealistic image of old ceramic tiles with grout discoloration in a hallway, natural daylight, realistic textures, no watermarks",
        "Photorealistic image of damaged rubber flooring in a gym, ambient lighting, professional angle, no text or logos",
        "Photorealistic image of stained oak hardwood floor in a dining room, window light, realistic detail, no watermarks",
        "Photorealistic image of worn terrazzo floor with cracks in a lobby, natural lighting, professional photography, no text",
        "Photorealistic image of dirty industrial floor with oil stains in a warehouse, overhead lights, high resolution, no logos",
        "Photorealistic image of old cork flooring with indentations in an office, natural daylight, realistic textures, no text",
        "Photorealistic image of damaged bamboo floor with water stains in a sunroom, soft natural light, professional quality, no watermarks",
        "Photorealistic image of worn slate floor with chips in an entryway, ambient lighting, realistic detail, no text or logos",
        "Photorealistic image of stained concrete with cracks in a patio area, natural outdoor light, professional photography, no watermarks"
    ],
    "after": [
        "Photorealistic image of beautifully restored hardwood floor with glossy finish and perfect shine in a residential room, natural daylight from windows, professional photography, 8k quality, no text or logos",
        "Photorealistic image of perfectly restored commercial tile floor with pristine grout in an office space, natural lighting, flawless finish, no watermarks",
        "Photorealistic image of professionally cleaned carpet looking brand new in a living room, soft natural light, perfect texture, no text",
        "Photorealistic image of newly sealed concrete floor with smooth finish in a garage, overhead lighting, pristine condition, no logos",
        "Photorealistic image of perfectly restored laminate flooring with seamless edges in a kitchen, natural window light, professional photography, no text",
        "Photorealistic image of polished marble floor with mirror-like shine in an entrance hall, ambient lighting, high resolution, no watermarks",
        "Photorealistic image of newly installed vinyl flooring with perfect seams in a bathroom, natural light, flawless finish, no text or logos",
        "Photorealistic image of restored parquet floor with perfect alignment and glossy finish in a bedroom, soft daylight, professional quality, no watermarks",
        "Photorealistic image of professionally cleaned linoleum floor with perfect shine in a commercial kitchen, fluorescent lighting, pristine condition, no text",
        "Photorealistic image of sealed and polished stone floor in a basement, natural light from small windows, professional photography, no logos",
        "Photorealistic image of newly applied epoxy floor coating with glossy finish in a workshop, overhead lighting, high resolution, no text",
        "Photorealistic image of restored ceramic tiles with pristine white grout in a hallway, natural daylight, perfect finish, no watermarks",
        "Photorealistic image of new rubber flooring with perfect surface in a gym, ambient lighting, professional angle, no text or logos",
        "Photorealistic image of refinished oak hardwood floor with beautiful shine in a dining room, window light, flawless detail, no watermarks",
        "Photorealistic image of restored terrazzo floor with polished surface in a lobby, natural lighting, professional photography, no text",
        "Photorealistic image of cleaned and sealed industrial floor in a warehouse, overhead lights, high resolution, no logos",
        "Photorealistic image of new cork flooring with perfect surface in an office, natural daylight, pristine condition, no text",
        "Photorealistic image of restored bamboo floor with protective coating in a sunroom, soft natural light, professional quality, no watermarks",
        "Photorealistic image of sealed slate floor with enhanced color in an entryway, ambient lighting, beautiful finish, no text or logos",
        "Photorealistic image of polished concrete with decorative finish in a patio area, natural outdoor light, professional photography, no watermarks"
    ],
    "intervention_jobsite": [
        "Photorealistic image of professional floor installer measuring and marking floor surface, natural lighting, realistic hands and tools, no text or logos",
        "Photorealistic image of worker applying floor coating with roller, workshop setting, natural light, professional photography, no watermarks",
        "Photorealistic image of craftsman sanding hardwood floor with professional equipment, dust in air, realistic scene, no text",
        "Photorealistic image of installer laying tile with spacers and level, close-up shot, natural lighting, no logos or watermarks",
        "Photorealistic image of worker mixing floor compound in bucket, construction site, realistic textures, no text",
        "Photorealistic image of professional cleaning floor with industrial machine, commercial space, natural light, no watermarks",
        "Photorealistic image of craftsman cutting flooring material with precision saw, workshop, realistic detail, no text or logos",
        "Photorealistic image of installer applying adhesive to subfloor with trowel, close-up, natural lighting, no watermarks",
        "Photorealistic image of worker inspecting floor surface with flashlight, professional setting, realistic scene, no text",
        "Photorealistic image of team carrying flooring materials into building, outdoor shot, natural daylight, no logos",
        "Photorealistic image of professional using laser level on floor, construction site, realistic equipment, no text or watermarks",
        "Photorealistic image of worker applying grout between tiles with rubber float, close-up, natural light, no text",
        "Photorealistic image of craftsman operating floor buffer machine, commercial space, realistic motion blur, no watermarks",
        "Photorealistic image of installer checking floor flatness with straight edge, professional setting, natural lighting, no logos",
        "Photorealistic image of worker removing old flooring with pry bar, demolition phase, realistic detail, no text",
        "Photorealistic image of professional applying floor sealer with mop, warehouse setting, natural light, no watermarks",
        "Photorealistic image of team installing underfloor heating system, construction site, realistic wiring, no text or logos",
        "Photorealistic image of craftsman using pneumatic nailer for hardwood installation, close-up, natural lighting, no watermarks",
        "Photorealistic image of worker vacuuming floor before installation, clean workspace, professional photography, no text",
        "Photorealistic image of installer using tapping block and hammer on laminate, close-up shot, realistic hands, no logos",
        "Photorealistic image of professional measuring moisture levels with meter, construction site, natural light, no text or watermarks",
        "Photorealistic image of worker spreading self-leveling compound on floor, smooth pour, realistic textures, no text",
        "Photorealistic image of craftsman installing baseboard trim along new floor, detailed work, natural lighting, no watermarks",
        "Photorealistic image of team unloading flooring boxes from truck, outdoor setting, realistic scene, no logos",
        "Photorealistic image of professional cutting carpet with utility knife, close-up, precise work, no text or watermarks",
        "Photorealistic image of worker applying primer to concrete subfloor with roller, warehouse, natural light, no text",
        "Photorealistic image of installer using rubber mallet on tile installation, close-up shot, realistic hands, no watermarks",
        "Photorealistic image of craftsman operating walk-behind floor scraper, demolition work, realistic equipment, no logos",
        "Photorealistic image of professional checking expansion gaps with spacers, installation phase, natural lighting, no text",
        "Photorealistic image of worker cleaning tools and equipment after job, workshop setting, realistic detail, no watermarks",
        "Photorealistic image of team discussing floor plan with blueprints, construction site, professional meeting, no text or logos",
        "Photorealistic image of installer using circular saw to cut vinyl plank, outdoor workspace, natural light, no watermarks",
        "Photorealistic image of craftsman applying wood filler to floor gaps, close-up, precise work, no text",
        "Photorealistic image of professional using edge sander on hardwood perimeter, detailed work, realistic scene, no logos",
        "Photorealistic image of worker arranging flooring samples for client selection, showroom setting, natural lighting, no text or watermarks"
    ],
    "final_result": [
        "Photorealistic wide shot of completely renovated living room with beautiful new hardwood floor, natural window light, professional interior photography, no text or logos",
        "Photorealistic image of finished commercial lobby with pristine tile floor and reflections, ambient lighting, high-end result, no watermarks",
        "Photorealistic wide angle of restored bedroom with elegant parquet flooring, soft natural light, professional photography, no text",
        "Photorealistic image of completed kitchen renovation with seamless laminate floor, bright natural lighting, perfect finish, no logos",
        "Photorealistic wide shot of finished office space with polished concrete floor, modern aesthetic, professional photography, no text or watermarks",
        "Photorealistic image of renovated bathroom with new luxury vinyl floor, natural light, flawless installation, no text",
        "Photorealistic wide angle of completed dining room with refinished oak floor, window light, beautiful result, no watermarks",
        "Photorealistic image of finished retail space with glossy epoxy floor, commercial lighting, professional photography, no logos",
        "Photorealistic wide shot of restored hallway with pristine marble floor and reflections, natural daylight, no text or watermarks",
        "Photorealistic image of completed gym with new rubber flooring, ambient lighting, professional finish, no text",
        "Photorealistic wide angle of renovated entryway with sealed stone floor, natural light, elegant result, no watermarks",
        "Photorealistic image of finished basement with new carpet installation, soft lighting, cozy atmosphere, no logos or text",
        "Photorealistic wide shot of completed warehouse with industrial floor coating, overhead lights, professional photography, no watermarks",
        "Photorealistic image of restored sunroom with bamboo flooring, natural outdoor light, beautiful finish, no text",
        "Photorealistic wide angle of finished patio with decorative concrete, outdoor natural light, professional result, no logos or watermarks"
    ],
    "equipment_process_team": [
        "Photorealistic image of professional floor sanding machine on wooden floor, close-up shot, natural lighting, realistic equipment detail, no text or logos",
        "Photorealistic image of industrial floor cleaning machine in commercial space, side angle, professional photography, no watermarks",
        "Photorealistic image of floor installation tools laid out neatly - trowels, spacers, levels, cutters, natural light, organized workspace, no text",
        "Photorealistic image of professional team of three workers in work clothes standing together, construction site background, natural daylight, realistic faces and hands, no logos",
        "Photorealistic image of floor buffer machine with polishing pads, warehouse setting, close-up detail, professional equipment, no text or watermarks",
        "Photorealistic image of laser level projecting lines on floor surface, construction site, realistic light beams, professional tool, no text",
        "Photorealistic image of team of two craftsmen reviewing floor plans together, workshop setting, natural lighting, realistic interaction, no watermarks or logos",
        "Photorealistic image of pneumatic flooring nailer with air compressor, close-up shot, professional equipment, realistic textures, no text",
        "Photorealistic image of moisture meter and testing equipment on floor, construction site, natural light, professional tools, no watermarks",
        "Photorealistic image of professional installation crew of four workers, group photo at completed project, natural outdoor light, realistic faces, no text or logos"
    ]
}


def create_folder_structure(base_path):
    """Create folder structure for all companies"""
    for company in COMPANIES:
        company_path = Path(base_path) / company
        company_path.mkdir(parents=True, exist_ok=True)
        print(f"Created folder: {company_path}")


def generate_image_runware(prompt, output_path, width=1024, height=1024):
    """Generate image using Runware API"""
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
        "model": "runware:101@1",  # High quality photorealistic model
        "steps": 30,
        "CFGScale": 7.5,
        "outputFormat": "JPG",
        "outputType": "base64Data",
        "numberResults": 1
    }
    
    try:
        # Send as array
        response = requests.post(API_URL, headers=headers, json=[task], timeout=120)
        response.raise_for_status()
        
        result = response.json()
        
        # Save image from base64
        # Response format: {"data": [{"imageBase64Data": "..."}]}
        image_data = None
        
        if isinstance(result, dict) and 'data' in result and len(result['data']) > 0:
            image_data = result['data'][0].get('imageBase64Data', '')
        elif isinstance(result, list) and len(result) > 0:
            image_data = result[0].get('imageBase64Data', '')
        
        if image_data:
            import base64
            with open(output_path, "wb") as f:
                f.write(base64.b64decode(image_data))
            return True
        
        return False
        
    except Exception as e:
        print(f"Error generating image: {e}")
        return False


def generate_images_for_company(company_name, base_path, sample_only=False):
    """Generate all images for a single company"""
    company_path = Path(base_path) / company_name
    image_count = 0
    
    print(f"\n{'='*60}")
    print(f"Generating images for: {company_name}")
    print(f"{'='*60}\n")
    
    # Generate Before/After images (40 total: 20 before + 20 after)
    print("Generating Before/After images...")
    for i in range(20):
        if sample_only and image_count >= 10:
            break
            
        # Before image
        before_prompt = PROMPTS["before"][i % len(PROMPTS["before"])]
        before_path = company_path / f"before_{i+1:02d}.jpg"
        print(f"  Generating: before_{i+1:02d}.jpg")
        if generate_image_runware(before_prompt, before_path):
            image_count += 1
            print(f"    ✓ Success ({image_count} total)")
        else:
            print(f"    ✗ Failed")
        
        time.sleep(2)  # Rate limiting
        
        if sample_only and image_count >= 10:
            break
        
        # After image (matching angle)
        after_prompt = PROMPTS["after"][i % len(PROMPTS["after"])]
        after_path = company_path / f"after_{i+1:02d}.jpg"
        print(f"  Generating: after_{i+1:02d}.jpg")
        if generate_image_runware(after_prompt, after_path):
            image_count += 1
            print(f"    ✓ Success ({image_count} total)")
        else:
            print(f"    ✗ Failed")
        
        time.sleep(2)  # Rate limiting
    
    if sample_only and image_count >= 10:
        print(f"\n✓ Sample generation complete: {image_count} images")
        return image_count
    
    # Generate Intervention/Jobsite images (35)
    print("\nGenerating Intervention/Jobsite images...")
    for i in range(35):
        prompt = PROMPTS["intervention_jobsite"][i % len(PROMPTS["intervention_jobsite"])]
        output_path = company_path / f"intervention_{i+1:02d}.jpg"
        print(f"  Generating: intervention_{i+1:02d}.jpg")
        if generate_image_runware(prompt, output_path):
            image_count += 1
            print(f"    ✓ Success ({image_count} total)")
        else:
            print(f"    ✗ Failed")
        
        time.sleep(2)  # Rate limiting
    
    # Generate Final Result images (15)
    print("\nGenerating Final Result images...")
    for i in range(15):
        prompt = PROMPTS["final_result"][i % len(PROMPTS["final_result"])]
        output_path = company_path / f"final_result_{i+1:02d}.jpg"
        print(f"  Generating: final_result_{i+1:02d}.jpg")
        if generate_image_runware(prompt, output_path):
            image_count += 1
            print(f"    ✓ Success ({image_count} total)")
        else:
            print(f"    ✗ Failed")
        
        time.sleep(2)  # Rate limiting
    
    # Generate Equipment/Process/Team images (10)
    print("\nGenerating Equipment/Process/Team images...")
    for i in range(10):
        prompt = PROMPTS["equipment_process_team"][i % len(PROMPTS["equipment_process_team"])]
        output_path = company_path / f"equipment_{i+1:02d}.jpg"
        print(f"  Generating: equipment_{i+1:02d}.jpg")
        if generate_image_runware(prompt, output_path):
            image_count += 1
            print(f"    ✓ Success ({image_count} total)")
        else:
            print(f"    ✗ Failed")
        
        time.sleep(2)  # Rate limiting
    
    print(f"\n✓ Completed {company_name}: {image_count} images generated")
    return image_count


def main():
    """Main execution function"""
    base_path = Path.cwd()
    
    print("="*60)
    print("PHOTOREALISTIC IMAGE GENERATION")
    print("="*60)
    print(f"Total companies: {len(COMPANIES)}")
    print(f"Images per company: 100")
    print(f"Total images to generate: {len(COMPANIES) * 100}")
    print("="*60)
    
    # Create folder structure
    print("\nCreating folder structure...")
    create_folder_structure(base_path)
    
    # Generate sample for first company
    print("\n" + "="*60)
    print("GENERATING SAMPLE (10 images for validation)")
    print("="*60)
    sample_company = COMPANIES[0]
    generate_images_for_company(sample_company, base_path, sample_only=True)
    
    # Ask for validation
    print("\n" + "="*60)
    print("VALIDATION REQUIRED")
    print("="*60)
    print(f"Please check the sample images in: {base_path / sample_company}")
    user_input = input("\nDo you want to proceed with full generation? (yes/no): ")
    
    if user_input.lower() not in ['yes', 'y']:
        print("Generation cancelled by user.")
        return
    
    # Generate for all companies
    print("\n" + "="*60)
    print("STARTING FULL GENERATION")
    print("="*60)
    
    total_images = 0
    start_time = time.time()
    
    for idx, company in enumerate(COMPANIES, 1):
        if company == sample_company:
            # Complete the remaining images for sample company
            print(f"\n[{idx}/{len(COMPANIES)}] Completing: {company}")
            # Generate remaining 90 images
            count = generate_images_for_company(company, base_path, sample_only=False)
        else:
            print(f"\n[{idx}/{len(COMPANIES)}] Processing: {company}")
            count = generate_images_for_company(company, base_path, sample_only=False)
        
        total_images += count
        
        # Progress update
        elapsed = time.time() - start_time
        avg_time_per_company = elapsed / idx
        remaining_companies = len(COMPANIES) - idx
        estimated_remaining = avg_time_per_company * remaining_companies
        
        print(f"\nProgress: {idx}/{len(COMPANIES)} companies completed")
        print(f"Total images generated: {total_images}")
        print(f"Estimated time remaining: {estimated_remaining/3600:.1f} hours")
    
    # Final summary
    print("\n" + "="*60)
    print("GENERATION COMPLETE")
    print("="*60)
    print(f"Total companies processed: {len(COMPANIES)}")
    print(f"Total images generated: {total_images}")
    print(f"Total time: {(time.time() - start_time)/3600:.1f} hours")
    print(f"Output directory: {base_path}")
    print("="*60)


if __name__ == "__main__":
    main()
