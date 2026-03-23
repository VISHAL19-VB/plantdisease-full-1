# ──────────────────────────────────────────────
#  utils.py  –  GPU-optimized prediction
# ──────────────────────────────────────────────

import os
import logging
import warnings

os.environ["TF_CPP_MIN_LOG_LEVEL"]  = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

warnings.filterwarnings("ignore")
logging.getLogger("tensorflow").setLevel(logging.ERROR)

import numpy as np
import tensorflow as tf
tf.get_logger().setLevel("ERROR")
tf.autograph.set_verbosity(0)

from tensorflow.keras.preprocessing import image  # type: ignore

import config
from disease_info import get_disease_info

# ── Module-level cache ────────────────────────
_model       = None
_class_names = None


def _setup_gpu():
    """Enable GPU memory growth."""
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        for gpu in gpus:
            try:
                tf.config.experimental.set_memory_growth(gpu, True)
            except RuntimeError:
                pass


def _load_model() -> tf.keras.Model:
    """Load model from disk once and cache it."""
    global _model
    if _model is None:
        if not os.path.exists(config.MODEL_PATH):
            raise FileNotFoundError(
                f"Model not found at '{config.MODEL_PATH}'. "
                "Please run  python train.py  first."
            )
        _setup_gpu()
        print("[utils] Loading model...")
        _model = tf.keras.models.load_model(config.MODEL_PATH)
        print("[utils] ✅ Model loaded and cached")
    return _model


def _get_class_names() -> list:
    """Read and cache class names from training folder."""
    global _class_names
    if _class_names is None:
        _class_names = sorted(
            d for d in os.listdir(config.TRAIN_FOLDER)
            if os.path.isdir(os.path.join(config.TRAIN_FOLDER, d))
        )
        print(f"[utils] ✅ {len(_class_names)} classes loaded")
    return _class_names


def reload_model():
    """Force fresh reload after retraining."""
    global _model, _class_names
    _model       = None
    _class_names = None
    print("[utils] Cache cleared — will reload on next prediction")


def predict_image(img_path: str):
    """
    Run inference on a single image.

    Returns
    -------
    class_label  : str
    confidence   : float (0.0 – 1.0)
    disease_data : dict
    """
    os.makedirs(config.UNKNOWN_FOLDER, exist_ok=True)

    model       = _load_model()
    class_names = _get_class_names()

    # ── Preprocess ────────────────────────────
    img       = image.load_img(
        img_path,
        target_size=(config.IMAGE_SIZE, config.IMAGE_SIZE)
    )
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    # ── Predict ───────────────────────────────
    predictions = model.predict(img_array, verbose=0)
    confidence  = float(np.max(predictions))
    class_index = int(np.argmax(predictions))

    # ── Low confidence → save as unknown ──────
    if confidence < config.CONFIDENCE_THRESHOLD:
        # Use retrain.py to safely save unknown image
        try:
            import retrain
            retrain.save_unknown_image(img_path)
        except Exception:
            pass
        return (
            "Unknown / Possible New Disease",
            confidence,
            get_disease_info("__unknown__")
        )

    class_label  = class_names[class_index]
    disease_data = get_disease_info(class_label)
    return class_label, confidence, disease_data
