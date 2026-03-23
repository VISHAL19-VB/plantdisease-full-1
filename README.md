# 🌿 Plant Disease Detection System

Real-world plant disease classifier built on **ResNet-50** + **PlantVillage dataset**.  
Detects **38 conditions** across 14 plant species and provides actionable treatment & prevention advice.

---

## 📁 Project Structure

```
plant_disease_detection/
├── app.py              # Flask web application
├── config.py           # All configuration in one place
├── disease_info.py     # Disease database (symptoms, treatment, prevention)
├── utils.py            # Image prediction with model caching
├── train.py            # Model training script (ResNet-50)
├── retrain.py          # Background auto-retraining for new diseases
├── requirements.txt    # pip dependencies
├── environment.yml     # Anaconda environment
│
├── model/              # ← saved model goes here (auto-created)
├── dataset/
│   ├── train/          # ← put PlantVillage folders here
│   └── unknown/        # low-confidence images (auto-created)
└── uploads/            # uploaded leaf images (auto-created)
```

---

## 🚀 Setup (Anaconda — Recommended)

### Step 1 — Create & activate the conda environment
```bash
conda env create -f environment.yml
conda activate plant_disease
```

### Step 2 — Prepare the PlantVillage dataset
1. Download the PlantVillage dataset (Kaggle or official source).
2. Place the **train** split folders directly inside `dataset/train/`.

Your folder should look like this:
```
dataset/train/
    Apple___Apple_scab/
    Apple___Black_rot/
    Apple___Cedar_apple_rust/
    Apple___healthy/
    Blueberry___healthy/
    Cherry_(including_sour)___Powdery_mildew/
    ... (all 38 folders)
```

### Step 3 — Train the model
```bash
python train.py
```
This will:
- Fine-tune ResNet-50 on your dataset
- Save the best model to `model/plant_resnet50.h5`
- Use early stopping so training stops automatically when accuracy plateaus

> ⏱ Training time: ~30 min on GPU · ~2–4 hours on CPU (with full PlantVillage dataset)

### Step 4 — Start the web server
```bash
python app.py
```
Open your browser at: **http://localhost:5000**

---

## 🖥️ Using the App

1. Open http://localhost:5000
2. Click the upload zone and select a leaf image
3. Click **Detect Disease**
4. The result page shows:
   - **Plant name** and **disease name**
   - **Confidence percentage** with a visual bar
   - **Severity** (None / Medium / High / Critical)
   - **Symptoms** list
   - **Treatment** steps
   - **Prevention** tips

---

## ⚙️ Configuration (`config.py`)

| Setting | Default | Description |
|---|---|---|
| `IMAGE_SIZE` | 224 | Input image size (px) |
| `BATCH_SIZE` | 32 | Training batch size |
| `EPOCHS` | 10 | Max training epochs (early stopping applies) |
| `CONFIDENCE_THRESHOLD` | 0.70 | Below this → "Unknown / Possible New Disease" |
| `RETRAIN_TRIGGER` | 10 | Auto-retrain after this many unknown images |

---

## 🌱 Supported Plants & Conditions

| Plant | Conditions Detected |
|-------|-------------------|
| Apple | Apple Scab, Black Rot, Cedar Apple Rust, Healthy |
| Blueberry | Healthy |
| Cherry | Powdery Mildew, Healthy |
| Corn | Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy |
| Grape | Black Rot, Esca (Black Measles), Leaf Blight, Healthy |
| Orange | Citrus Greening (HLB) |
| Peach | Bacterial Spot, Healthy |
| Bell Pepper | Bacterial Spot, Healthy |
| Potato | Early Blight, Late Blight, Healthy |
| Raspberry | Healthy |
| Soybean | Healthy |
| Squash | Powdery Mildew |
| Strawberry | Leaf Scorch, Healthy |
| Tomato | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy |

---

## 🔁 Auto-Retraining

When the model is not confident (< 70 %) about a prediction:
- The image is saved to `dataset/unknown/`
- Once 10 unknown images accumulate, background retraining starts automatically
- The model is updated and cached predictions use the new weights immediately

---

## 🐛 Troubleshooting

| Error | Fix |
|-------|-----|
| `Model not found at model/plant_resnet50.h5` | Run `python train.py` first |
| `No module named tensorflow` | Activate conda env: `conda activate plant_disease` |
| Slow prediction | Normal on first call (model loads). Subsequent calls use cache. |
| Low accuracy | Increase `EPOCHS` in `config.py` and retrain |
| CUDA / GPU errors | TF will fall back to CPU automatically — no action needed |

---

## 📋 Notes

- `opencv-python-headless` is used instead of `opencv-python` to avoid display/GUI conflicts on servers and headless Anaconda environments.
- The model uses **mixed-precision** ResNet-50 fine-tuning — top 30 layers unfrozen.
- Data augmentation (flip, rotate, zoom, contrast) is applied during training to improve real-world robustness.
