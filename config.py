# ──────────────────────────────────────────────
#  config.py  –  Central configuration
# ──────────────────────────────────────────────

IMAGE_SIZE   = 224
BATCH_SIZE   = 64
EPOCHS       = 10

MODEL_PATH   = "model/plant_resnet50"   # SavedModel format — no .h5

CONFIDENCE_THRESHOLD = 0.30   # below this → saved as unknown for review
UNKNOWN_FOLDER       = "dataset/unknown"
TRAIN_FOLDER         = "dataset/train"
UPLOAD_FOLDER        = "uploads"

# Trigger background retrain after this many unknown images
RETRAIN_TRIGGER = 20           # increased — more data = better retrain

# GPU settings
MIXED_PRECISION = False        # keep False — prevents CUDA crash on RTX 3050
