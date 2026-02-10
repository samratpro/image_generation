# CONFIGURATION GUIDE

## How to Control Image Generation

Open `generate_images_v2.py` and edit the **EASY CONFIGURATION** section at the top (lines 8-32).

---

## 🎯 Quick Examples

### Example 1: Generate 1 Image Per Category (20 images per company)
```python
IMAGES_PER_CATEGORY = 1  # Just 1 image per category
IMAGE_WIDTH = 640
IMAGE_HEIGHT = 640
COMPANIES = [...]  # All 15 companies
```
**Result**: 20 categories × 1 image × 15 companies = **300 total images**

---

### Example 2: Test with Just ONE Company
```python
IMAGES_PER_CATEGORY = 1
IMAGE_WIDTH = 640
IMAGE_HEIGHT = 640
COMPANIES = ["Optima Standing"]  # Only first company
```
**Result**: 20 categories × 1 image × 1 company = **20 total images**

---

### Example 3: Generate 5 Images Per Category (Full Set)
```python
IMAGES_PER_CATEGORY = 5  # Maximum variety
IMAGE_WIDTH = 640
IMAGE_HEIGHT = 640
COMPANIES = [...]  # All 15 companies
```
**Result**: 20 categories × 5 images × 15 companies = **1,500 total images**

---

## 📝 Configuration Options

### IMAGES_PER_CATEGORY
**What it does**: Controls how many images to generate for each service category  
**Options**: 1, 2, 3, 4, or 5  
**Default**: 1

```python
IMAGES_PER_CATEGORY = 1  # Minimum - 20 images per company
IMAGES_PER_CATEGORY = 2  # 40 images per company
IMAGES_PER_CATEGORY = 3  # 60 images per company
IMAGES_PER_CATEGORY = 4  # 80 images per company
IMAGES_PER_CATEGORY = 5  # Maximum - 100 images per company
```

---

### IMAGE_WIDTH & IMAGE_HEIGHT
**What it does**: Sets the resolution of generated images  
**Client requested**: 640×640 pixels  
**Default**: 640×640

```python
IMAGE_WIDTH = 640   # Width in pixels
IMAGE_HEIGHT = 640  # Height in pixels
```

**Other common sizes**:
- 512×512 (smaller, faster)
- 640×640 (client requested) ✓
- 1024×1024 (higher quality, slower)

---

### COMPANIES
**What it does**: Selects which companies to generate images for  
**Options**:
- All 15 companies (default)
- Just one company for testing
- Any subset of companies

**Test with one company**:
```python
COMPANIES = ["Optima Standing"]
```

**Test with a few companies**:
```python
COMPANIES = [
    "Optima Standing",
    "FM SERVICES",
    "Artisan Bertrand"
]
```

**All companies** (default):
```python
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
```

---

### SAMPLE_COUNT
**What it does**: Number of sample images to generate before asking for confirmation  
**Default**: 10

```python
SAMPLE_COUNT = 5   # Quick preview
SAMPLE_COUNT = 10  # Default
SAMPLE_COUNT = 20  # More samples
```

---

## 🚀 Recommended Workflow

### Step 1: Test with 1 Company, 1 Image Per Category
```python
IMAGES_PER_CATEGORY = 1
IMAGE_WIDTH = 640
IMAGE_HEIGHT = 640
COMPANIES = ["Optima Standing"]
SAMPLE_COUNT = 5
```
Run: `python generate_images_v2.py`  
**Result**: 20 images in ~5 minutes

---

### Step 2: If Happy, Generate for All Companies
```python
IMAGES_PER_CATEGORY = 1
IMAGE_WIDTH = 640
IMAGE_HEIGHT = 640
COMPANIES = [...]  # All 15 companies
SAMPLE_COUNT = 10
```
Run: `python generate_images_v2.py`  
**Result**: 300 images in ~1 hour

---

### Step 3: If Client Wants More Variety
```python
IMAGES_PER_CATEGORY = 3  # or 5 for maximum
IMAGE_WIDTH = 640
IMAGE_HEIGHT = 640
COMPANIES = [...]  # All 15 companies
```
Run: `python generate_images_v2.py`  
**Result**: 900 images (or 1,500 with IMAGES_PER_CATEGORY=5)

---

## 📊 Time & Cost Estimates

### With IMAGES_PER_CATEGORY = 1 (640×640)
- **Per image**: ~8-10 seconds
- **Per company**: ~3-4 minutes (20 images)
- **All 15 companies**: ~50-60 minutes (300 images)

### With IMAGES_PER_CATEGORY = 5 (640×640)
- **Per image**: ~8-10 seconds
- **Per company**: ~15-20 minutes (100 images)
- **All 15 companies**: ~4-5 hours (1,500 images)

---

## 💡 Tips

1. **Start small**: Test with 1 company first
2. **Check quality**: Review sample images before full generation
3. **Save API credits**: Use IMAGES_PER_CATEGORY = 1 unless client needs variety
4. **Faster generation**: Smaller resolution = faster (but 640×640 is already fast)

---

## 🔧 How to Edit

1. Open `generate_images_v2.py` in any text editor
2. Find the **EASY CONFIGURATION** section (lines 8-32)
3. Change the values you want
4. Save the file
5. Run: `python generate_images_v2.py`

---

## ✅ Current Settings (Default)

```python
IMAGES_PER_CATEGORY = 1   # 20 images per company
IMAGE_WIDTH = 640         # Client requested
IMAGE_HEIGHT = 640        # Client requested
COMPANIES = [...]         # All 15 companies
SAMPLE_COUNT = 10         # 10 sample images first
```

**Total**: 20 × 15 = **300 images**  
**Time**: ~50-60 minutes  
**Size**: 640×640 pixels each

---

*Last Updated: 2026-02-09*
