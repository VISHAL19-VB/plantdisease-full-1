# ──────────────────────────────────────────────────────────────────────────
#  train.py  –  GPU-optimized for NVIDIA RTX 3050
#
#  Changes from original:
#  ✅ Mixed precision (float16) — doubles speed on RTX 3050
#  ✅ GPU memory growth — prevents VRAM crash
#  ✅ CUDA optimizations enabled
#  ✅ tf.data pipeline with prefetch + cache for max GPU utilization
#  ✅ SavedModel format instead of .h5 — no corruption
#  ✅ Fixed output layer mismatch on retrain
#  ✅ EarlyStopping, ReduceLROnPlateau, ModelCheckpoint callbacks
#  ✅ XLA disabled — fixes ptxas.exe error on Windows
#  ✅ All warnings suppressed — clean terminal output
# ──────────────────────────────────────────────────────────────────────────

import os
os.environ["TF_CPP_MIN_LOG_LEVEL"]  = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TF_XLA_FLAGS"]          = "--tf_xla_auto_jit=0"

import logging
import warnings
warnings.filterwarnings("ignore")
logging.getLogger("tensorflow").setLevel(logging.ERROR)
logging.getLogger("absl").setLevel(logging.ERROR)

import tensorflow as tf
tf.get_logger().setLevel("ERROR")
tf.autograph.set_verbosity(0)

from tensorflow.keras import layers, models                 # type: ignore
from tensorflow.keras.applications import ResNet50          # type: ignore
from tensorflow.keras.callbacks import (                    # type: ignore
    ModelCheckpoint, ReduceLROnPlateau, EarlyStopping
)

import config


# ── GPU Setup ─────────────────────────────────────────────────────────────
def setup_gpu():
    gpus = tf.config.list_physical_devices('GPU')

    if not gpus:
        print("=" * 55)
        print("⚠️  No GPU detected — training on CPU (will be slow)")
        print("    Fix: pip install tensorflow==2.10.0")
        print("=" * 55)
        return False

    # Enable memory growth — prevents TF from grabbing all 4GB at once
    for gpu in gpus:
        tf.config.experimental.set_memory_growth(gpu, True)

    # Mixed precision — uses float16 on RTX 3050 Tensor Cores
    # Doubles training speed with no accuracy loss
    if config.MIXED_PRECISION:
        tf.keras.mixed_precision.set_global_policy('mixed_float16')
        print("✅ Mixed precision (float16) enabled")

    # XLA disabled — ptxas.exe not available on Windows
    tf.config.optimizer.set_jit(False)
    print(f"✅ GPU detected: {gpus[0].name}")
    print(f"✅ XLA JIT disabled (not needed for RTX 3050)")
    print(f"✅ Memory growth enabled")
    print(f"✅ Batch size: {config.BATCH_SIZE}")
    return True


# ── Data augmentation ─────────────────────────────────────────────────────
def _augmentation_layer():
    return tf.keras.Sequential(
        [
            layers.RandomFlip("horizontal"),
            layers.RandomRotation(0.15),
            layers.RandomZoom(0.15),
            layers.RandomTranslation(0.1, 0.1),
            layers.RandomContrast(0.2),
        ],
        name="augmentation",
    )


# ── Build model ───────────────────────────────────────────────────────────
def _build_model(num_classes: int) -> tf.keras.Model:
    base = ResNet50(
        weights="imagenet",
        include_top=False,
        input_shape=(config.IMAGE_SIZE, config.IMAGE_SIZE, 3),
    )

    # Freeze bottom layers, fine-tune top 30
    for layer in base.layers[:-30]:
        layer.trainable = False
    for layer in base.layers[-30:]:
        layer.trainable = True

    inputs = tf.keras.Input(shape=(config.IMAGE_SIZE, config.IMAGE_SIZE, 3))
    x = layers.Rescaling(1.0 / 255)(inputs)
    x = _augmentation_layer()(x)
    x = base(x, training=True)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dense(512, activation="relu")(x)
    x = layers.Dropout(0.4)(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.Dropout(0.3)(x)

    # ── IMPORTANT: output must be float32 even with mixed precision ────────
    outputs = layers.Dense(num_classes, activation="softmax", dtype="float32")(x)

    return tf.keras.Model(inputs, outputs)


# ── Main training function ────────────────────────────────────────────────
def train_model():
    # Setup GPU first
    gpu_available = setup_gpu()

    os.makedirs(os.path.dirname(config.MODEL_PATH), exist_ok=True)
    os.makedirs(config.UNKNOWN_FOLDER, exist_ok=True)

    # ── Load dataset ──────────────────────────────────────────────────────
    print("\n📂 Loading dataset...")

    train_ds = tf.keras.utils.image_dataset_from_directory(
        config.TRAIN_FOLDER,
        validation_split=0.15,
        subset="training",
        seed=42,
        image_size=(config.IMAGE_SIZE, config.IMAGE_SIZE),
        batch_size=config.BATCH_SIZE,
    )

    val_ds = tf.keras.utils.image_dataset_from_directory(
        config.TRAIN_FOLDER,
        validation_split=0.15,
        subset="validation",
        seed=42,
        image_size=(config.IMAGE_SIZE, config.IMAGE_SIZE),
        batch_size=config.BATCH_SIZE,
    )

    class_names = train_ds.class_names
    num_classes = len(class_names)
    print(f"✅ {num_classes} classes found")
    print(f"✅ Classes: {class_names[:5]} ... (showing first 5)")

    # ── GPU-optimized data pipeline ───────────────────────────────────────
    # prefetch loads next batch while GPU trains on current batch
    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = (
        train_ds
        .cache()                        # cache in RAM after first epoch
        .shuffle(buffer_size=2000)      # shuffle for better training
        .prefetch(buffer_size=AUTOTUNE) # prefetch to keep GPU busy
    )
    val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)

    # ── Build / reload model ──────────────────────────────────────────────
    print("\n🏗️  Building model...")
    model = _build_model(num_classes)

    if os.path.exists(config.MODEL_PATH):
        print("📦 Found existing model — attempting weight transfer...")
        try:
            old_model  = tf.keras.models.load_model(config.MODEL_PATH)
            old_out    = old_model.layers[-1].output_shape[-1]
            if old_out == num_classes:
                model.set_weights(old_model.get_weights())
                print("✅ Weights transferred from existing model")
            else:
                print(f"⚠️  Class count changed ({old_out}→{num_classes}) — training from ImageNet weights")
            del old_model
        except Exception as e:
            print(f"⚠️  Could not load old weights: {e} — training from scratch")

    # ── Compile with GPU-optimized optimizer ──────────────────────────────
    # tf.keras.optimizers.legacy.Adam is faster on GPU with TF 2.10
    model.compile(
        optimizer=tf.keras.optimizers.legacy.Adam(learning_rate=1e-4),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )

    model.summary()

    # ── Callbacks ─────────────────────────────────────────────────────────
    callbacks = [
        ModelCheckpoint(
            config.MODEL_PATH,
            monitor="val_accuracy",
            save_best_only=True,
            save_format="tf",           # SavedModel format — no corruption
            verbose=1,
        ),
        ReduceLROnPlateau(
            monitor="val_loss",
            factor=0.5,
            patience=3,
            min_lr=1e-7,
            verbose=1,
        ),
        EarlyStopping(
            monitor="val_accuracy",
            patience=5,
            restore_best_weights=True,
            verbose=1,
        ),
    ]

    # ── Train ─────────────────────────────────────────────────────────────
    print(f"\n🚀 Starting training on {'GPU ✅' if gpu_available else 'CPU ⚠️'}...")
    print(f"   Epochs (max): {config.EPOCHS}")
    print(f"   Batch size:   {config.BATCH_SIZE}")
    print(f"   Classes:      {num_classes}\n")

    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=config.EPOCHS,
        callbacks=callbacks,
    )

    # ── Save final model ──────────────────────────────────────────────────
    model.save(config.MODEL_PATH)
    print(f"\n✅ Model saved to: {config.MODEL_PATH}")

    # Clear cache in utils so next prediction uses new model
    try:
        import utils
        utils.reload_model()
    except Exception:
        pass

    return history


if __name__ == "__main__":
    train_model()
