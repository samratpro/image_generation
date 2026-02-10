import os
import json
import time
import requests
import uuid
from pathlib import Path

# ============================================================================
# EASY CONFIGURATION - CHANGE THESE SETTINGS
# ============================================================================

# IMAGE SETTINGS
IMAGES_PER_CATEGORY = 1  # Change this: 1, 2, 3, 4, or 5 images per category
IMAGE_WIDTH = 640        # Client requested: 640x640
IMAGE_HEIGHT = 640       # Client requested: 640x640

# COMPANY SELECTION
# To test with just ONE company, uncomment the line below:
# COMPANIES = ["Optima Standing"]  # Only first company

# To generate for ALL companies, use this (default):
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

# SAMPLE VALIDATION
SAMPLE_COUNT = 10  # Number of sample images to generate before asking for confirmation

# ============================================================================
# API CONFIGURATION (Don't change unless needed)
# ============================================================================
RUNWARE_API_KEY = "cMZUeX2k9uM4IatQpVBLPQb5sjxxJ4ik"
API_URL = "https://api.runware.ai/v1"

# Service categories - 100 images total per company
# 5 images per category × 20 categories = 100 images
CATEGORIES = [
    "plomberie_chauffage_installation",      # 5 images
    "plomberie_chauffage_depannage",         # 5 images
    "cvc_installation",                       # 5 images
    "cvc_maintenance",                        # 5 images
    "electricite_depannage",                  # 5 images
    "electricite_installation",               # 5 images
    "apres_sinistre_remise_etat",            # 5 images
    "apres_sinistre_fuite",                  # 5 images
    "revetements_sols_preparation",          # 5 images
    "revetements_sols_pose",                 # 5 images
    "vitrerie_urgence",                      # 5 images
    "vitrerie_remplacement",                 # 5 images
    "menuiserie_reparation",                 # 5 images
    "menuiserie_pose",                       # 5 images
    "couverture_infiltrations",              # 5 images
    "couverture_reparation",                 # 5 images
    "bardage_pose",                          # 5 images
    "bardage_entretien",                     # 5 images
    "paysagisme_entretien",                  # 5 images
    "paysagisme_amenagement"                 # 5 images
]

# Detailed prompts for each category (5 variations each)
# Updated for natural, documentary-style photography with natural skin texture
PROMPTS = {
    "plomberie_chauffage_installation": [
        "Natural documentary photo of plumber working on radiator installation, casual work pose, natural skin texture, ambient room lighting, real construction environment, candid moment, unretouched, no text",
        "Realistic photo of heating pipes being connected, worker's hands in natural position, natural skin, soft daylight from window, authentic work scene, unretouched, no logos",
        "Candid shot of plumber adjusting boiler controls, natural work posture, natural skin texture, everyday lighting, real residential setting, documentary style, unretouched, no watermarks",
        "Natural photo of bathroom plumbing work in progress, tools scattered realistically, natural skin, natural shadows, authentic construction site, unretouched, no text",
        "Documentary-style image of underfloor heating installation, worker kneeling naturally, natural skin texture, soft natural light, real work environment, no staging, unretouched, no logos"
    ],
    "plomberie_chauffage_depannage": [
        "Natural photo of plumber fixing leak under sink, realistic work position, natural skin texture, kitchen ambient light, authentic repair scene, candid moment, unretouched, no text",
        "Documentary shot of technician checking boiler, casual stance, natural skin, natural indoor lighting, real maintenance work, no staging, unretouched, no logos",
        "Candid image of plumber repairing radiator valve, natural hand position, natural skin texture, soft window light, authentic work moment, unretouched, no watermarks",
        "Real-life photo of emergency plumbing repair, worker focused on task, natural skin, ambient lighting, genuine work environment, unretouched, no text",
        "Natural shot of heating diagnostic work, technician with gauge, natural skin texture, everyday lighting, authentic service call, unretouched, no logos"
    ],
    "cvc_installation": [
        "Documentary photo of HVAC tech installing AC unit, natural work pose, natural skin texture, soft daylight, real installation site, candid moment, unretouched, no text",
        "Natural image of ventilation duct work, worker's hands in realistic position, natural skin, construction site lighting, authentic scene, unretouched, no logos",
        "Candid shot of AC system installation, casual work stance, natural skin texture, ambient light, real commercial setting, documentary style, unretouched, no watermarks",
        "Realistic photo of heat pump installation outdoors, natural posture, natural skin, daylight, authentic outdoor work, no staging, unretouched, no text",
        "Natural image of ventilation grille fitting, worker concentrating, natural skin texture, soft indoor light, real office environment, unretouched, no logos"
    ],
    "cvc_maintenance": [
        "Documentary photo of HVAC tech cleaning AC filters, natural work position, natural skin texture, ambient lighting, real maintenance scene, candid shot, unretouched, no text",
        "Natural image of AC unit inspection, technician with multimeter, natural skin, soft light, authentic diagnostic work, no staging, unretouched, no logos",
        "Candid shot of ventilation maintenance, worker on ladder naturally, natural skin texture, construction lighting, real work environment, unretouched, no watermarks",
        "Realistic photo of refrigerant check, natural hand position with gauges, natural skin, daylight, authentic service work, unretouched, no text",
        "Natural image of rooftop AC maintenance, technician working casually, natural skin texture, outdoor light, real commercial setting, unretouched, no logos"
    ],
    "electricite_depannage": [
        "Documentary photo of electrician at electrical panel, natural stance, natural skin texture, ambient room light, real repair work, candid moment, unretouched, no text",
        "Natural image of electrical troubleshooting, worker with multimeter, natural skin, soft lighting, authentic diagnostic scene, no staging, unretouched, no logos",
        "Candid shot of outlet repair, realistic hand position, natural skin texture, everyday lighting, real residential work, documentary style, unretouched, no watermarks",
        "Realistic photo of emergency electrical work, technician with flashlight, natural skin, natural shadows, authentic intervention, unretouched, no text",
        "Natural image of circuit breaker replacement, worker focused, natural skin texture, ambient light, real electrical panel, unretouched, no logos"
    ],
    "electricite_installation": [
        "Documentary photo of electrical panel installation, natural work pose, natural skin texture, construction site lighting, real installation work, candid shot, unretouched, no text",
        "Natural image of LED lighting installation, worker on ladder casually, natural skin, soft daylight, authentic office work, no staging, unretouched, no logos",
        "Candid shot of electrical wiring work, realistic hand positions, natural skin texture, ambient light, real construction site, documentary style, unretouched, no watermarks",
        "Realistic photo of smart home wiring, technician working naturally, natural skin, indoor lighting, authentic installation, unretouched, no text",
        "Natural image of outdoor electrical box installation, worker focused, natural skin texture, daylight, real exterior work, unretouched, no logos"
    ],
    "apres_sinistre_remise_etat": [
        "Documentary photo of water damage restoration, worker removing drywall, natural pose, natural skin texture, ambient light, real disaster site, candid moment, unretouched, no text",
        "Natural image of fire damage cleanup, team working casually, natural skin, soft lighting, authentic restoration scene, no staging, unretouched, no logos",
        "Candid shot of mold remediation work, worker in protective gear naturally, natural skin texture, construction lighting, real intervention, unretouched, no watermarks",
        "Realistic photo of wall reconstruction, natural work position, natural skin, daylight, authentic repair work, unretouched, no text",
        "Natural image of flooring replacement after damage, worker kneeling naturally, natural skin texture, ambient light, real restoration site, unretouched, no logos"
    ],
    "apres_sinistre_fuite": [
        "Documentary photo of leak detection with thermal camera, technician in natural stance, natural skin texture, soft lighting, real diagnostic work, candid shot, unretouched, no text",
        "Natural image of ceiling leak repair, worker on ladder casually, natural skin, ambient light, authentic emergency work, no staging, unretouched, no logos",
        "Candid shot of pipe leak detection, realistic work position, natural skin texture, everyday lighting, real plumbing diagnostic, documentary style, unretouched, no watermarks",
        "Realistic photo of emergency water shutoff, technician working naturally, natural skin, soft shadows, authentic intervention, unretouched, no text",
        "Natural image of moisture testing, worker with meter, natural skin texture, ambient light, real leak investigation, unretouched, no logos"
    ],
    "revetements_sols_preparation": [
        "Documentary photo of floor grinding work, worker operating machine naturally, natural skin texture, construction lighting, real preparation site, candid moment, unretouched, no text",
        "Natural image of old flooring removal, casual work pose, natural skin, ambient light, authentic demolition scene, no staging, unretouched, no logos",
        "Candid shot of floor leveling, worker spreading compound, natural skin texture, soft lighting, real construction work, documentary style, unretouched, no watermarks",
        "Realistic photo of subfloor cleaning, natural work position, natural skin, daylight, authentic preparation work, unretouched, no text",
        "Natural image of floor moisture testing, technician with tool, natural skin texture, ambient light, real inspection scene, unretouched, no logos"
    ],
    "revetements_sols_pose": [
        "Documentary photo of hardwood floor installation, worker laying planks naturally, natural skin texture, soft daylight, real installation site, candid shot, unretouched, no text",
        "Natural image of tile installation, realistic hand position with tools, natural skin, ambient lighting, authentic flooring work, no staging, unretouched, no logos",
        "Candid shot of vinyl plank laying, worker kneeling casually, natural skin texture, construction light, real work environment, documentary style, unretouched, no watermarks",
        "Realistic photo of carpet installation, natural work pose with stretcher, natural skin, soft light, authentic installation, unretouched, no text",
        "Natural image of epoxy floor application, worker with roller, natural skin texture, ambient garage light, real coating work, unretouched, no logos"
    ],
    "vitrerie_urgence": [
        "Documentary photo of broken window repair, glazier working naturally, natural skin texture, ambient light, real emergency scene, candid moment, unretouched, no text",
        "Natural image of storefront boarding, worker with tools casually, natural skin, soft lighting, authentic emergency work, no staging, unretouched, no logos",
        "Candid shot of glass removal, realistic safety gloves, natural skin texture, everyday lighting, real repair work, documentary style, unretouched, no watermarks",
        "Realistic photo of night glass replacement, technician with work lights, natural skin, natural shadows, authentic emergency call, unretouched, no text",
        "Natural image of broken door securing, worker focused, natural skin texture, ambient light, real emergency intervention, unretouched, no logos"
    ],
    "vitrerie_remplacement": [
        "Documentary photo of window pane installation, glazier working naturally, natural skin texture, soft daylight, real replacement work, candid shot, unretouched, no text",
        "Natural image of double-glazed window fitting, realistic hand position, natural skin, ambient lighting, authentic installation, no staging, unretouched, no logos",
        "Candid shot of window measurement, worker with tape measure casually, natural skin texture, construction light, real preparation work, documentary style, unretouched, no watermarks",
        "Realistic photo of sealant application, natural work pose, natural skin, soft light, authentic finishing work, unretouched, no text",
        "Natural image of large window installation, team with suction cups, natural skin texture, daylight, real commercial work, unretouched, no logos"
    ],
    "menuiserie_reparation": [
        "Documentary photo of door frame repair, carpenter working naturally, natural skin texture, ambient room light, real repair scene, candid moment, unretouched, no text",
        "Natural image of window frame adjustment, realistic tool use, natural skin, soft daylight, authentic carpentry work, no staging, unretouched, no logos",
        "Candid shot of hinge repair, worker with screwdriver casually, natural skin texture, everyday lighting, real maintenance work, documentary style, unretouched, no watermarks",
        "Realistic photo of wood rot repair, natural work position, natural skin, ambient light, authentic restoration, unretouched, no text",
        "Natural image of sliding door adjustment, technician focused, natural skin texture, soft light, real repair work, unretouched, no logos"
    ],
    "menuiserie_pose": [
        "Documentary photo of interior door installation, carpenter working naturally, natural skin texture, soft daylight, real installation site, candid shot, unretouched, no text",
        "Natural image of exterior door fitting, realistic work pose with level, natural skin, ambient lighting, authentic installation, no staging, unretouched, no logos",
        "Candid shot of cabinet installation, worker positioning unit casually, natural skin texture, kitchen light, real carpentry work, documentary style, unretouched, no watermarks",
        "Realistic photo of window frame installation, natural hand position, natural skin, construction lighting, authentic fitting work, unretouched, no text",
        "Natural image of trim molding installation, carpenter focused, natural skin texture, soft light, real finishing work, unretouched, no logos"
    ],
    "couverture_infiltrations": [
        "Documentary photo of roof leak inspection, roofer with flashlight naturally, natural skin texture, attic lighting, real diagnostic work, candid moment, unretouched, no text",
        "Natural image of roof infiltration repair, worker applying patch casually, natural skin, daylight, authentic emergency work, no staging, unretouched, no logos",
        "Candid shot of chimney sealing, realistic work position, natural skin texture, outdoor light, real waterproofing work, documentary style, unretouched, no watermarks",
        "Realistic photo of roof sealant application, roofer working naturally, natural skin, soft shadows, authentic repair, unretouched, no text",
        "Natural image of roof valley inspection, worker on roof casually, natural skin texture, daylight, real diagnostic scene, unretouched, no logos"
    ],
    "couverture_reparation": [
        "Documentary photo of roof tile replacement, roofer working naturally on pitched roof, natural skin texture, daylight, real repair work, candid shot, unretouched, no text",
        "Natural image of shingle repair, realistic hammer use, natural skin, outdoor lighting, authentic roofing work, no staging, unretouched, no logos",
        "Candid shot of flat roof membrane repair, worker kneeling casually, natural skin texture, soft daylight, real maintenance work, documentary style, unretouched, no watermarks",
        "Realistic photo of chimney flashing repair, natural work position, natural skin, outdoor light, authentic metalwork, unretouched, no text",
        "Natural image of gutter repair, roofer on ladder naturally, natural skin texture, daylight, real maintenance scene, unretouched, no logos"
    ],
    "bardage_pose": [
        "Documentary photo of wood siding installation, worker measuring naturally, natural skin texture, outdoor daylight, real installation site, candid moment, unretouched, no text",
        "Natural image of fiber cement siding, realistic work pose, natural skin, soft lighting, authentic exterior work, no staging, unretouched, no logos",
        "Candid shot of metal cladding installation, team working casually, natural skin texture, construction light, real commercial work, documentary style, unretouched, no watermarks",
        "Realistic photo of composite panel installation, natural hand position, natural skin, daylight, authentic siding work, unretouched, no text",
        "Natural image of insulation behind siding, worker focused, natural skin texture, outdoor light, real energy upgrade, unretouched, no logos"
    ],
    "bardage_entretien": [
        "Documentary photo of siding pressure washing, worker with spray naturally, natural skin texture, outdoor daylight, real cleaning work, candid shot, unretouched, no text",
        "Natural image of siding repainting, painter working casually, natural skin, soft outdoor light, authentic maintenance, no staging, unretouched, no logos",
        "Candid shot of damaged panel replacement, realistic work position, natural skin texture, daylight, real repair work, documentary style, unretouched, no watermarks",
        "Realistic photo of siding caulking, worker applying sealant naturally, natural skin, outdoor lighting, authentic maintenance, unretouched, no text",
        "Natural image of siding inspection, contractor on ladder casually, natural skin texture, daylight, real assessment work, unretouched, no logos"
    ],
    "paysagisme_entretien": [
        "Documentary photo of lawn mowing, gardener with commercial mower naturally, natural skin texture, outdoor sunlight, real maintenance work, candid moment, unretouched, no text",
        "Natural image of hedge trimming, worker with equipment casually, natural skin, soft daylight, authentic landscaping, no staging, unretouched, no logos",
        "Candid shot of garden weeding, realistic work pose in flower bed, natural skin texture, outdoor light, real maintenance scene, documentary style, unretouched, no watermarks",
        "Realistic photo of leaf cleanup, landscaper with blower naturally, natural skin, autumn light, authentic yard work, unretouched, no text",
        "Natural image of tree pruning, worker with pole saw casually, natural skin texture, outdoor daylight, real tree care, unretouched, no logos"
    ],
    "paysagisme_amenagement": [
        "Documentary photo of paver patio installation, landscaper laying stones naturally, natural skin texture, outdoor daylight, real hardscaping work, candid shot, unretouched, no text",
        "Natural image of tree planting, worker with shovel casually, natural skin, soft outdoor light, authentic landscaping, no staging, unretouched, no logos",
        "Candid shot of landscape lighting installation, realistic work position, natural skin texture, evening light, real outdoor work, documentary style, unretouched, no watermarks",
        "Realistic photo of stone wall building, mason working naturally, natural skin, daylight, authentic hardscaping, unretouched, no text",
        "Natural image of irrigation system installation, landscaper with pipes casually, natural skin texture, outdoor light, real installation work, unretouched, no logos"
    ]
}


def create_folder_structure(base_path):
    """Create folder structure for all companies"""
    for company in COMPANIES:
        company_path = Path(base_path) / company
        company_path.mkdir(parents=True, exist_ok=True)
        print(f"Created folder: {company_path}")


def generate_image_runware(prompt, output_path, width=None, height=None):
    """Generate image using Runware API"""
    # Use configured dimensions if not specified
    if width is None:
        width = IMAGE_WIDTH
    if height is None:
        height = IMAGE_HEIGHT
    
    headers = {
        "Authorization": f"Bearer {RUNWARE_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Runware API expects an array of task objects
    task = {
        "taskType": "imageInference",
        "taskUUID": str(uuid.uuid4()),  # Must be a valid UUIDv4
        "positivePrompt": prompt,
        "negativePrompt": "text, logo, watermark, signature, phone number, email, address, screenshot, deformed hands, deformed objects, artifacts, blurry, low quality, cartoon, anime, drawing, staged, posed, studio lighting, perfect skin, airbrushed, retouched, smooth skin, polished, glamour, beauty filter, sharp skin, plastic skin, doll-like",
        "width": width,
        "height": height,
        "model": "civitai:4201@130072",  # Realistic Vision - Natural documentary style (best for authentic work photos)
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
    
    # Generate images per category based on IMAGES_PER_CATEGORY setting
    for category in CATEGORIES:
        if sample_only and image_count >= SAMPLE_COUNT:
            break
        
        print(f"Category: {category.replace('_', ' ').title()}")
        
        prompts = PROMPTS[category]
        
        # Use IMAGES_PER_CATEGORY setting (1-5)
        for i in range(IMAGES_PER_CATEGORY):
            if sample_only and image_count >= SAMPLE_COUNT:
                break
            
            prompt = prompts[i % len(prompts)]
            filename = f"{category}_{i+1:02d}.jpg"
            output_path = company_path / filename
            
            print(f"  Generating: {filename}")
            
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
    
    # Calculate totals based on configuration
    images_per_company = len(CATEGORIES) * IMAGES_PER_CATEGORY
    total_images = len(COMPANIES) * images_per_company
    
    print("="*60)
    print("PHOTOREALISTIC IMAGE GENERATION")
    print("Multi-Trade Service Companies")
    print("="*60)
    print(f"Configuration:")
    print(f"  - Image size: {IMAGE_WIDTH}x{IMAGE_HEIGHT} pixels")
    print(f"  - Images per category: {IMAGES_PER_CATEGORY}")
    print(f"  - Categories: {len(CATEGORIES)}")
    print(f"  - Companies: {len(COMPANIES)}")
    print(f"  - Images per company: {images_per_company}")
    print(f"  - Total images to generate: {total_images}")
    print("="*60)
    
    # Create folder structure
    print("\nCreating folder structure...")
    create_folder_structure(base_path)
    
    # Generate sample for first company
    print("\n" + "="*60)
    print(f"GENERATING SAMPLE ({SAMPLE_COUNT} images for validation)")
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
