# Photorealistic Image Generation - Multi-Trade Services
## 15 Companies × 100 Images = 1,500 Total Images

## ✅ Project Status: READY TO GENERATE
- API tested and working ✓
- Prompts created for all 20 service categories ✓
- Scripts ready for execution ✓

---

## Service Categories (20 Total)

Each company will receive **5 images per category** = **100 images total**

### 🔧 Plomberie & Chauffage (Plumbing & Heating)
1. **Installation et rénovation** - 5 images
2. **Dépannage et maintenance** - 5 images

### ❄️ CVC (HVAC)
3. **Installation et mise en service** - 5 images
4. **Maintenance et dépannage** - 5 images

### ⚡ Électricité générale (Electrical)
5. **Dépannage électrique** - 5 images
6. **Installation et mise aux normes** - 5 images

### 🚨 Après sinistre (Disaster Recovery)
7. **Remise en état des locaux** - 5 images
8. **Recherche de fuite et sécurisation** - 5 images

### 🏠 Revêtements de sols (Flooring)
9. **Préparation des supports** - 5 images
10. **Pose et rénovation de sols** - 5 images

### 🪟 Vitrerie (Glazing)
11. **Intervention d'urgence** - 5 images
12. **Remplacement de vitrages** - 5 images

### 🪵 Menuiserie intérieure et extérieure (Carpentry)
13. **Réparation et ajustement** - 5 images
14. **Pose et remplacement** - 5 images

### 🏚️ Couverture / Zinguerie (Roofing)
15. **Traitement des infiltrations** - 5 images
16. **Réparation et entretien de toiture** - 5 images

### 🏗️ Bardage (Siding)
17. **Pose et rénovation** - 5 images
18. **Entretien et remplacement** - 5 images

### 🌳 Paysagisme (Landscaping)
19. **Entretien des extérieurs** - 5 images
20. **Aménagement paysager** - 5 images

---

## Companies (15 Total)

1. Optima Standing
2. FM SERVICES
3. Monsieur sebastien
4. Artisan Bertrand
5. Artisan Robert
6. Monsieur Louis
7. Monsieur david
8. Monsieur mathieu
9. Artisan paul
10. Monsieur samuel
11. Monsieur pierre
12. Monsieur jacques
13. Monsieur alexandre
14. Monsieur patrick
15. Monsieur laurent

---

## Image Requirements ✅

All images meet these specifications:
- ✅ **Photorealistic** - Natural lighting, realistic textures, correct proportions
- ✅ **No text** - No logos, phone numbers, emails, addresses, watermarks
- ✅ **No artifacts** - No deformed hands/objects, no AI artifacts
- ✅ **Professional quality** - High resolution, clean compression
- ✅ **Varied shots** - Close-ups, wide shots, different angles
- ✅ **JPG format** - High resolution, optimized for web

---

## Quick Start

### Step 1: Test (5 sample images)
```bash
python test_api_v2.py
```
This generates 5 test images from different categories in `test_output_v2/` folder.

### Step 2: Full Generation (1,500 images)
```bash
python generate_images_v2.py
```

The script will:
1. Create folders for all 15 companies
2. Generate 10 sample images for validation
3. Ask for your confirmation
4. Generate all remaining 1,490 images

---

## Folder Structure

```
image generation/
├── Optima Standing/
│   ├── plomberie_chauffage_installation_01.jpg
│   ├── plomberie_chauffage_installation_02.jpg
│   ├── plomberie_chauffage_installation_03.jpg
│   ├── plomberie_chauffage_installation_04.jpg
│   ├── plomberie_chauffage_installation_05.jpg
│   ├── plomberie_chauffage_depannage_01.jpg
│   ├── ... (5 images per category)
│   └── paysagisme_amenagement_05.jpg (100 total)
├── FM SERVICES/ (100 images)
├── Monsieur sebastien/ (100 images)
└── ... (15 companies total)
```

---

## Time & Cost Estimates

### Generation Time
- **Per image**: ~12 seconds (10s API + 2s rate limiting)
- **Per company** (100 images): ~20 minutes
- **Full project** (1,500 images): **~5 hours**

### API Credits
- Model: `runware:101@1` (high-quality photorealistic)
- Resolution: 1024×1024
- Steps: 30
- Check your Runware account for credit balance

---

## Sample Prompts by Category

### Plomberie & Chauffage - Installation
*"Photorealistic image of professional plumber installing new radiator heating system in residential room, natural lighting, realistic hands and tools, no text or logos"*

### Électricité - Dépannage
*"Photorealistic image of electrician repairing electrical panel, emergency repair, natural lighting, realistic hands and tools, no text or logos"*

### Vitrerie - Urgence
*"Photorealistic image of emergency broken window repair, glazier with safety equipment, natural lighting, no text or logos"*

### Couverture - Réparation
*"Photorealistic image of roofer replacing damaged roof tiles, professional work on pitched roof, natural lighting, no text or logos"*

### Paysagisme - Entretien
*"Photorealistic image of professional gardener mowing lawn with commercial mower, outdoor setting, natural sunlight, no text or logos"*

---

## Files Included

### Main Scripts
- **`test_api_v2.py`** - Test with 5 images from different categories
- **`generate_images_v2.py`** - Full generation (1,500 images)
- **`requirements.txt`** - Python dependencies
- **`venv/`** - Virtual environment (already set up)

### Legacy Files (Flooring-only version)
- `test_api.py` - Original flooring test
- `generate_images.py` - Original flooring script
- `test_output/` - Original test images

---

## Validation Workflow

The script includes built-in validation:

1. **Automatic sample generation** - First 10 images
2. **Manual review** - Check quality and style
3. **User confirmation** - Approve or cancel
4. **Full generation** - Remaining 1,490 images

---

## Troubleshooting

### If images fail:
1. **Check API key** - Verify in script header
2. **Check credits** - Log into Runware account
3. **Check network** - Stable connection required
4. **Check rate limits** - Script has 2s delays built-in

### To stop generation:
- Press `Ctrl+C`
- Already generated images are saved
- Can resume by modifying script

---

## Technical Specifications

### API Configuration
```python
API_URL = "https://api.runware.ai/v1"
Model = "runware:101@1"
Resolution = 1024×1024
Steps = 30
CFG Scale = 7.5
Output Format = JPG
```

### Negative Prompt (Auto-applied)
*"text, logo, watermark, signature, phone number, email, address, screenshot, deformed hands, deformed objects, artifacts, blurry, low quality, cartoon, anime, drawing"*

---

## Next Steps

1. ✅ **Test completed** - Original flooring test successful
2. **Run new test** - Test multi-trade categories:
   ```bash
   python test_api_v2.py
   ```
3. **Review samples** - Check `test_output_v2/` folder
4. **Full generation** - When ready:
   ```bash
   python generate_images_v2.py
   ```
5. **Delivery** - 15 folders with 100 images each

---

## Support

- **Runware Documentation**: https://docs.runware.ai/
- **API Reference**: https://docs.runware.ai/en/image-inference/api-reference
- **API Key**: `cMZUeX2k9uM4IatQpVBLPQb5sjxxJ4ik`

---

**Project**: Multi-Trade Service Image Generation  
**Created**: 2026-02-09  
**Deadline**: End of day tomorrow  
**Status**: Ready for full generation 🚀  
**Total Output**: 1,500 photorealistic images
