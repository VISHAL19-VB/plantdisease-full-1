# ──────────────────────────────────────────────────────────────────────────
#  app.py  –  Flask web application for Plant Disease Detection
# ──────────────────────────────────────────────────────────────────────────

import os
import base64
import traceback

from flask import Flask, request, render_template_string

import config
import utils
import retrain

app = Flask(__name__)
os.makedirs(config.UPLOAD_FOLDER,  exist_ok=True)
os.makedirs(config.UNKNOWN_FOLDER, exist_ok=True)

# ── Pre-load model ONCE at startup — fixes 20 second delay ───────────────
print("🔄 Loading model into memory...")
try:
    utils._load_model()
    utils._get_class_names()
    print("✅ Model loaded — predictions will be fast (1-2 sec)")
except Exception as e:
    print(f"⚠️  Model not loaded yet: {e}")
    print("    Run python train.py first, then restart app.py")

# ── Severity colour mapping ───────────────────────────────────────────────
SEVERITY_STYLE = {
    "None":     ("🟢", "#2e7d32", "#e8f5e9"),
    "Medium":   ("🟡", "#f57f17", "#fffde7"),
    "High":     ("🟠", "#e65100", "#fff3e0"),
    "Critical": ("🔴", "#b71c1c", "#ffebee"),
    "Unknown":  ("⚪", "#546e7a", "#eceff1"),
}

# ── HTML TEMPLATES ────────────────────────────────────────────────────────

HOME_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Plant Disease Detection</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Segoe UI', Arial, sans-serif;
      background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 40%, #388e3c 100%);
      min-height: 100vh;
      display: flex; justify-content: center; align-items: center;
    }
    .card {
      background: rgba(255,255,255,0.97);
      border-radius: 20px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      padding: 48px 40px 40px;
      width: 460px;
      text-align: center;
    }
    .logo { font-size: 52px; margin-bottom: 8px; }
    h1 { color: #1b5e20; font-size: 26px; margin-bottom: 6px; }
    .subtitle { color: #558b2f; font-size: 14px; margin-bottom: 32px; }

    .upload-zone {
      border: 2px dashed #81c784;
      border-radius: 14px;
      padding: 30px 20px;
      cursor: pointer;
      transition: all 0.25s;
      margin-bottom: 20px;
      background: #f1f8e9;
    }
    .upload-zone:hover { border-color: #2e7d32; background: #e8f5e9; }
    .upload-zone input[type=file] { display: none; }
    .upload-icon { font-size: 36px; margin-bottom: 8px; }
    .upload-text { color: #555; font-size: 14px; }
    #file-name { margin-top: 8px; color: #2e7d32; font-size: 13px; font-weight: 600; }
    #preview { max-width: 100%; max-height: 160px; border-radius: 10px; margin-top: 12px; display: none; }

    button[type=submit] {
      width: 100%;
      background: linear-gradient(135deg, #2e7d32, #1b5e20);
      color: white;
      border: none;
      padding: 14px;
      font-size: 16px;
      font-weight: 600;
      border-radius: 10px;
      cursor: pointer;
      transition: transform 0.15s, box-shadow 0.15s;
      letter-spacing: 0.5px;
    }
    button[type=submit]:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(46,125,50,0.4); }

    .supported { margin-top: 18px; color: #aaa; font-size: 12px; }
    .plants { display: flex; flex-wrap: wrap; gap: 6px; justify-content: center; margin-top: 14px; }
    .plant-tag {
      background: #e8f5e9; color: #2e7d32;
      padding: 4px 10px; border-radius: 20px; font-size: 11px;
    }
  </style>
</head>
<body>
  <div class="card">
    <div class="logo">🌿</div>
    <h1>Plant Disease Detection</h1>
    <p class="subtitle">Powered by ResNet-50 · PlantVillage Dataset · 38 Conditions</p>

    <form method="POST" action="/predict" enctype="multipart/form-data">
      <div class="upload-zone" onclick="document.getElementById('file-input').click()">
        <input type="file" id="file-input" name="file" accept="image/*" required
               onchange="showPreview(this)">
        <div class="upload-icon">📷</div>
        <div class="upload-text">Click to select a leaf image</div>
        <div id="file-name">No file chosen</div>
        <img id="preview" src="" alt="Preview">
      </div>
      <button type="submit">🔍 Detect Disease</button>
    </form>

    <p class="supported">Supported plants:</p>
    <div class="plants">
      {% for p in plants %}
      <span class="plant-tag">{{ p }}</span>
      {% endfor %}
    </div>
  </div>

  <script>
    function showPreview(input) {
      const fname = document.getElementById('file-name');
      const preview = document.getElementById('preview');
      if (input.files && input.files[0]) {
        fname.textContent = input.files[0].name;
        const reader = new FileReader();
        reader.onload = e => {
          preview.src = e.target.result;
          preview.style.display = 'block';
        };
        reader.readAsDataURL(input.files[0]);
      }
    }
  </script>
</body>
</html>
"""

RESULT_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Detection Result – {{ info.display_name }}</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Segoe UI', Arial, sans-serif;
      background: linear-gradient(135deg, #1b5e20, #2e7d32, #388e3c);
      min-height: 100vh; padding: 30px 16px;
    }
    .page { max-width: 820px; margin: 0 auto; }

    /* ── Top header card ── */
    .header-card {
      background: white;
      border-radius: 20px;
      box-shadow: 0 10px 40px rgba(0,0,0,0.2);
      padding: 28px 32px;
      margin-bottom: 20px;
      display: flex; gap: 28px; align-items: flex-start;
      flex-wrap: wrap;
    }
    .leaf-img {
      width: 140px; height: 140px; object-fit: cover;
      border-radius: 14px;
      border: 3px solid {{ accent_color }};
      flex-shrink: 0;
    }
    .header-text { flex: 1; min-width: 200px; }
    .plant-label {
      background: #e8f5e9; color: #2e7d32;
      display: inline-block; padding: 4px 12px;
      border-radius: 20px; font-size: 13px; font-weight: 600;
      margin-bottom: 8px;
    }
    h1 { color: #1b2b1b; font-size: 24px; margin-bottom: 6px; }
    .description { color: #555; font-size: 14px; line-height: 1.6; margin-bottom: 14px; }

    /* Confidence bar */
    .conf-row { display: flex; align-items: center; gap: 12px; margin-bottom: 10px; }
    .conf-label { font-size: 13px; color: #888; white-space: nowrap; }
    .conf-bar-bg {
      flex: 1; height: 12px; background: #eee;
      border-radius: 6px; overflow: hidden;
    }
    .conf-bar-fill {
      height: 100%;
      background: linear-gradient(90deg, {{ accent_color }}, {{ accent_light }});
      border-radius: 6px;
      width: {{ conf_pct }}%;
    }
    .conf-value { font-weight: 700; color: {{ accent_color }}; font-size: 15px; white-space: nowrap; }

    /* Severity badge */
    .severity-badge {
      display: inline-flex; align-items: center; gap: 6px;
      padding: 6px 14px; border-radius: 20px;
      font-size: 13px; font-weight: 700;
      background: {{ sev_bg }}; color: {{ accent_color }};
    }

    /* ── Info cards ── */
    .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 20px; }
    @media (max-width: 600px) { .grid { grid-template-columns: 1fr; } }

    .info-card {
      background: white;
      border-radius: 16px;
      box-shadow: 0 4px 16px rgba(0,0,0,0.1);
      padding: 22px 24px;
    }
    .info-card h2 {
      font-size: 15px; font-weight: 700; color: {{ accent_color }};
      margin-bottom: 14px;
      display: flex; align-items: center; gap: 8px;
    }
    .info-card ul { list-style: none; padding: 0; }
    .info-card ul li {
      padding: 7px 0;
      border-bottom: 1px solid #f0f0f0;
      font-size: 13.5px; color: #333; line-height: 1.5;
      display: flex; gap: 8px;
    }
    .info-card ul li:last-child { border-bottom: none; }
    .bullet { color: {{ accent_color }}; flex-shrink: 0; }

    /* ── Back button ── */
    .back-btn {
      display: block; text-align: center;
      background: white; color: #1b5e20;
      padding: 14px; border-radius: 12px;
      text-decoration: none; font-weight: 700;
      font-size: 15px;
      box-shadow: 0 4px 16px rgba(0,0,0,0.1);
      transition: transform 0.15s, box-shadow 0.15s;
    }
    .back-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.15); }

    .full-width { grid-column: 1 / -1; }
  </style>
</head>
<body>
  <div class="page">

    <!-- ── Header ── -->
    <div class="header-card">
      <img class="leaf-img" src="data:image/jpeg;base64,{{ img_b64 }}" alt="Uploaded leaf">
      <div class="header-text">
        <div class="plant-label">🌱 {{ info.plant }}</div>
        <h1>{{ info.display_name }}</h1>
        <p class="description">{{ info.description }}</p>

        <div class="conf-row">
          <span class="conf-label">Confidence</span>
          <div class="conf-bar-bg">
            <div class="conf-bar-fill"></div>
          </div>
          <span class="conf-value">{{ conf_pct }}%</span>
        </div>

        <div>
          <span class="severity-badge">{{ sev_icon }} Severity: {{ info.severity }}</span>
        </div>
      </div>
    </div>

    <!-- ── Info grid ── -->
    <div class="grid">

      <!-- Symptoms -->
      <div class="info-card">
        <h2>⚠️ Symptoms</h2>
        <ul>
          {% for s in info.symptoms %}
          <li><span class="bullet">•</span> {{ s }}</li>
          {% endfor %}
        </ul>
      </div>

      <!-- Treatment -->
      <div class="info-card">
        <h2>💊 Treatment</h2>
        <ul>
          {% for t in info.treatment %}
          <li><span class="bullet">→</span> {{ t }}</li>
          {% endfor %}
        </ul>
      </div>

      <!-- Prevention (full width) -->
      <div class="info-card full-width">
        <h2>🛡️ Prevention</h2>
        <ul>
          {% for p in info.prevention %}
          <li><span class="bullet">✓</span> {{ p }}</li>
          {% endfor %}
        </ul>
      </div>

    </div>

    <!-- Back -->
    <a href="/" class="back-btn">⬅️ Analyse Another Image</a>

  </div>
</body>
</html>
"""

ERROR_HTML = """
<!DOCTYPE html><html><head><title>Error</title>
<style>
  body{font-family:Arial;background:#1b5e20;display:flex;justify-content:center;
       align-items:center;min-height:100vh;}
  .box{background:white;border-radius:16px;padding:40px;max-width:500px;text-align:center;}
  h2{color:#b71c1c;margin-bottom:12px;}
  pre{text-align:left;background:#f5f5f5;padding:12px;border-radius:8px;
      font-size:12px;overflow:auto;margin:16px 0;}
  a{color:#2e7d32;font-weight:bold;}
</style>
</head><body>
<div class="box">
  <h2>⚠️ Prediction Error</h2>
  <p>{{ message }}</p>
  {% if detail %}<pre>{{ detail }}</pre>{% endif %}
  <p><a href="/">← Go back</a></p>
</div>
</body></html>
"""

# ── Helpers ───────────────────────────────────────────────────────────────

PLANT_NAMES = [
    "Apple", "Blueberry", "Cherry", "Corn", "Grape",
    "Orange", "Peach", "Bell Pepper", "Potato", "Raspberry",
    "Soybean", "Squash", "Strawberry", "Tomato",
]


def _image_to_base64(path: str) -> str:
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode("utf-8")


# ── Routes ────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    return render_template_string(HOME_HTML, plants=PLANT_NAMES)


@app.route("/predict", methods=["POST"])
def predict():
    file = request.files.get("file")
    if not file or file.filename == "":
        return render_template_string(
            ERROR_HTML,
            message="No file was uploaded. Please select an image first.",
            detail=None,
        ), 400

    # Save uploaded file
    safe_name = os.path.basename(file.filename)
    file_path = os.path.join(config.UPLOAD_FOLDER, safe_name)
    file.save(file_path)

    try:
        class_label, confidence, disease_data = utils.predict_image(file_path)
    except FileNotFoundError as exc:
        return render_template_string(
            ERROR_HTML,
            message=str(exc),
            detail="Run  python train.py  first to train the model.",
        ), 503
    except Exception as exc:
        return render_template_string(
            ERROR_HTML,
            message="An unexpected error occurred during prediction.",
            detail=traceback.format_exc(),
        ), 500

    # Trigger background retraining if enough unknowns have accumulated
    retrain.check_and_retrain()

    # Severity styling
    severity     = disease_data.get("severity", "Unknown")
    sev_icon, accent_color, sev_bg = SEVERITY_STYLE.get(
        severity, SEVERITY_STYLE["Unknown"]
    )
    # Lighter tint for gradient bar end
    accent_light = accent_color + "99"

    conf_pct = round(confidence * 100, 1)
    img_b64  = _image_to_base64(file_path)

    return render_template_string(
        RESULT_HTML,
        info         = disease_data,
        class_label  = class_label,
        conf_pct     = conf_pct,
        img_b64      = img_b64,
        accent_color = accent_color,
        accent_light = accent_light,
        sev_bg       = sev_bg,
        sev_icon     = sev_icon,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
