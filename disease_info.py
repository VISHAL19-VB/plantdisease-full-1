# ──────────────────────────────────────────────────────────────────────────
#  disease_info.py  –  Complete solution database
#  Keys match EXACTLY with dataset/train folder names
# ──────────────────────────────────────────────────────────────────────────

DISEASE_INFO = {

    # ═══════════════════════════════════════════════════════════  APPLE  ════
    "Apple___Apple_scab": {
        "display_name": "Apple Scab",
        "plant": "Apple",
        "description": (
            "Fungal disease caused by Venturia inaequalis. "
            "Creates dark scabby lesions on leaves and fruit, "
            "leading to premature drop and unmarketable produce."
        ),
        "symptoms": [
            "Olive-green to brown velvety spots on leaves",
            "Dark, corky, scabby lesions on fruit surface",
            "Premature leaf and fruit drop",
            "Distorted or cracked fruit in severe cases",
        ],
        "treatment": [
            "Apply fungicides containing captan, myclobutanil, or thiophanate-methyl",
            "Begin sprays at green-tip stage; repeat every 7–10 days during wet weather",
            "Remove and destroy all fallen leaves and infected fruit immediately",
            "Prune trees to open the canopy and improve air circulation",
        ],
        "prevention": [
            "Plant resistant varieties (Liberty, Freedom, Enterprise, GoldRush)",
            "Rake and destroy leaf litter every autumn",
            "Apply dormant lime-sulfur spray before bud break each spring",
            "Use drip irrigation — avoid wetting foliage",
        ],
        "severity": "High",
    },

    "Apple___Black_rot": {
        "display_name": "Apple Black Rot",
        "plant": "Apple",
        "description": (
            "Caused by Botryosphaeria obtusa, infecting fruit, leaves, and bark. "
            "Mummified fruit and cankers serve as overwintering inoculum."
        ),
        "symptoms": [
            "Brown to black rotting lesions on fruit with concentric rings",
            "Purple-bordered leaf spots with brown centers ('frog-eye leaf spot')",
            "Cankers on branches with rough, cracked, peeling bark",
            "Mummified fruit remaining on the tree through winter",
        ],
        "treatment": [
            "Apply captan or thiophanate-methyl from pink stage through harvest",
            "Cut out all cankers and mummified fruit; remove 15 cm below visible infection",
            "Sterilize pruning tools with 70 % isopropyl alcohol between every cut",
            "Burn or bag all removed diseased material — do not compost",
        ],
        "prevention": [
            "Maintain tree vigor through balanced fertilization and irrigation",
            "Avoid bark wounds during cultivation or mowing",
            "Ensure good field drainage around the root zone",
            "Perform annual dormant pruning to remove all diseased wood",
        ],
        "severity": "High",
    },

    "Apple___Cedar_apple_rust": {
        "display_name": "Cedar Apple Rust",
        "plant": "Apple",
        "description": (
            "Caused by Gymnosporangium juniperi-virginianae. "
            "Requires both apple/crabapple AND juniper/cedar hosts to complete its life cycle."
        ),
        "symptoms": [
            "Bright orange-yellow spots on upper leaf surface in spring",
            "Tube-like spore structures (aecia) on leaf undersides",
            "Orange lesions with spore tubes on infected fruit",
            "Premature defoliation and fruit distortion in severe cases",
        ],
        "treatment": [
            "Apply myclobutanil or propiconazole from pink bud through 2nd cover spray",
            "Spray every 7–10 days during rainy spring periods",
            "Remove nearby infected junipers / red cedars if feasible",
        ],
        "prevention": [
            "Plant resistant apple varieties (Redfree, Goldrush, Williams Pride)",
            "Never plant apples near eastern red cedar or ornamental junipers",
            "In late winter, inspect and remove orange gelatinous galls from junipers",
        ],
        "severity": "Medium",
    },

    "Apple___healthy": {
        "display_name": "Healthy Apple",
        "plant": "Apple",
        "description": "The apple leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Scout orchard every 1–2 weeks during the growing season",
            "Maintain balanced nutrition — run a soil test annually",
            "Keep the orchard floor free of fallen leaves and fruit",
            "Follow a preventive fungicide calendar during high-risk weather windows",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════ BACKGROUND  ════
    "Background_without_leaves": {
        "display_name": "No Plant Detected",
        "plant": "N/A",
        "description": (
            "No plant leaf was detected in this image. "
            "Please upload a clear close-up photo of a plant leaf."
        ),
        "symptoms": ["No leaf detected in image"],
        "treatment": ["Please upload a clear leaf image"],
        "prevention": [
            "Take photo in good lighting",
            "Make sure the leaf fills most of the frame",
            "Use a plain background if possible",
            "Avoid blurry or dark images",
        ],
        "severity": "None",
    },

    # ═══════════════════════════════════════════════════════ BLUEBERRY  ════
    "Blueberry___healthy": {
        "display_name": "Healthy Blueberry",
        "plant": "Blueberry",
        "description": "The blueberry plant appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Maintain soil pH between 4.5 and 5.5 for optimal nutrient uptake",
            "Scout for mummy berry and Botrytis gray mold regularly",
            "Prune annually to open the canopy for better airflow",
            "Apply mulch to conserve moisture and suppress weeds",
        ],
        "severity": "None",
    },

    # ════════════════════════════════════════════════════════════ CHERRY ════
    # ── Keys match dataset: Cherry___  (NOT Cherry_(including_sour)___ ) ───
    "Cherry___Powdery_mildew": {
        "display_name": "Cherry Powdery Mildew",
        "plant": "Cherry (Sweet & Sour)",
        "description": (
            "Caused by Podosphaera clandestina. Forms a white powdery coating "
            "on young leaves and shoots, reducing growth and fruit quality."
        ),
        "symptoms": [
            "White powdery fungal growth on young leaves and shoot tips",
            "Infected leaves curl upward, pucker, and may turn brown",
            "Stunted, brittle shoot growth",
            "Reduced fruit set and quality",
        ],
        "treatment": [
            "Apply sulfur-based fungicide or potassium bicarbonate at first sign",
            "Use systemic fungicides (myclobutanil, trifloxystrobin) for heavy infection",
            "Remove and destroy severely infected shoots immediately",
            "Improve air circulation through targeted pruning",
        ],
        "prevention": [
            "Plant resistant cherry varieties where available",
            "Avoid excess nitrogen fertilization which promotes lush, susceptible growth",
            "Space trees to allow adequate air movement through the canopy",
            "Apply preventive sulfur sprays when warm, dry days follow cool nights",
        ],
        "severity": "Medium",
    },

    "Cherry___healthy": {
        "display_name": "Healthy Cherry",
        "plant": "Cherry (Sweet & Sour)",
        "description": "The cherry leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Monitor for brown rot and cherry leaf spot diseases",
            "Prune to maintain an open vase or modified central leader canopy",
            "Remove mummified fruit from tree and ground before winter",
            "Avoid overhead irrigation; use ground-level systems",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════════════ CORN  ════
    # ── Keys match dataset: Corn___  (NOT Corn_(maize)___ ) ─────────────────
    "Corn___Cercospora_leaf_spot Gray_leaf_spot": {
        "display_name": "Corn Gray Leaf Spot",
        "plant": "Corn (Maize)",
        "description": (
            "Caused by Cercospora zeae-maydis. Favored by high humidity and warm temperatures. "
            "One of the most yield-limiting foliar diseases of corn."
        ),
        "symptoms": [
            "Rectangular gray to tan lesions running parallel to leaf veins",
            "Lesions coalesce, killing large sections of leaf area",
            "Grayish cast visible across severely infected fields",
            "Disease progresses from lower leaves upward",
        ],
        "treatment": [
            "Apply foliar fungicides (azoxystrobin, pyraclostrobin) at tasseling (VT stage)",
            "Critical spray window: VT through R2 (blister) growth stages",
            "Destroy infected crop residue by plowing after harvest",
        ],
        "prevention": [
            "Plant resistant hybrids — consult university extension ratings for your region",
            "Rotate corn with non-host crops (soybean, wheat) every year",
            "Incorporate or till surface residue to reduce overwintering inoculum",
            "Avoid planting continuous corn in the same field",
        ],
        "severity": "High",
    },

    "Corn___Common_rust": {
        "display_name": "Corn Common Rust",
        "plant": "Corn (Maize)",
        "description": (
            "Caused by Puccinia sorghi. Brick-red pustules appear on both leaf surfaces. "
            "Cool, humid weather accelerates epidemic development."
        ),
        "symptoms": [
            "Small, powdery, brick-red to brown pustules on both leaf surfaces",
            "Pustules turn dark brown-black as they mature",
            "Severe infection leads to early leaf death and reduced grain fill",
            "Most damaging if heavy infection occurs before silking",
        ],
        "treatment": [
            "Apply strobilurin or triazole fungicides at first pustule appearance",
            "Economic threshold: >5 % leaf area infected before tasseling",
            "Repeat application if disease pressure continues in wet weather",
        ],
        "prevention": [
            "Plant resistant hybrids (most modern commercial hybrids carry adequate resistance)",
            "Scout fields weekly from V6 growth stage onward through grain fill",
            "Early planting helps crops escape peak spore pressure in late season",
            "Rotate fields to reduce local inoculum buildup",
        ],
        "severity": "Medium",
    },

    "Corn___Northern_Leaf_Blight": {
        "display_name": "Corn Northern Leaf Blight",
        "plant": "Corn (Maize)",
        "description": (
            "Caused by Exserohilum turcicum. Produces long cigar-shaped lesions "
            "that rapidly expand and can devastate yield in susceptible hybrids."
        ),
        "symptoms": [
            "Long (2.5–15 cm) cigar-shaped, gray-green to tan lesions on leaves",
            "Lesions start on lower leaves and progress upward",
            "Dark olive-green/black spore masses visible inside lesions in humid weather",
            "Premature plant death and severe yield loss in susceptible hybrids",
        ],
        "treatment": [
            "Apply propiconazole or azoxystrobin fungicides if infection is detected early",
            "Best spray timing: VT through R1 (silking) growth stages",
            "Deep plow infected crop residue immediately after harvest",
        ],
        "prevention": [
            "Plant hybrids with Ht1 or Ht2 race-specific resistance genes",
            "Rotate corn with soybean or small grains",
            "Reduce surface residue through tillage in fields with a history of NLB",
            "Avoid overly dense plant populations that restrict canopy airflow",
        ],
        "severity": "High",
    },

    "Corn___healthy": {
        "display_name": "Healthy Corn",
        "plant": "Corn (Maize)",
        "description": "The corn leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Scout from V6 stage through grain fill, checking for foliar diseases",
            "Maintain balanced soil fertility — avoid excessive nitrogen application",
            "Use certified disease-free, treated seed",
            "Rotate crops annually to break disease cycles",
        ],
        "severity": "None",
    },

    # ════════════════════════════════════════════════════════════ GRAPE  ════
    "Grape___Black_rot": {
        "display_name": "Grape Black Rot",
        "plant": "Grape",
        "description": (
            "Caused by Guignardia bidwellii. Infects berries, leaves, and shoots. "
            "Can destroy 80–100 % of the crop in a wet season if unmanaged."
        ),
        "symptoms": [
            "Tan/brown circular leaf spots with dark purple-brown borders",
            "Infected berries turn brown, then shrivel into hard black mummies",
            "Dark elongated lesions on shoots, tendrils, and cluster stems",
            "Most severe during warm, wet weather from bloom through fruit set",
        ],
        "treatment": [
            "Apply fungicides (myclobutanil, mancozeb, or captan) starting at bud break",
            "Critical spray windows: 2 weeks before bloom through 4 weeks after bloom",
            "Remove all mummies, infected berries, and diseased leaves immediately",
            "Do not compost diseased material — burn or bag it",
        ],
        "prevention": [
            "Train vines on a trellis system to maximize canopy airflow",
            "Remove all mummies before bud break every spring",
            "Choose resistant varieties where available (e.g., Marquette, Frontenac)",
            "Avoid overhead irrigation; use drip or sub-surface systems",
        ],
        "severity": "High",
    },

    "Grape___Esca_(Black_Measles)": {
        "display_name": "Grape Esca (Black Measles)",
        "plant": "Grape",
        "description": (
            "A complex fungal trunk disease involving Phaeomoniella chlamydospora, "
            "Phaeoacremonium, and Fomitiporia species. Affects woody tissue and has no cure."
        ),
        "symptoms": [
            "Tiger-stripe pattern of yellow/red interveinal chlorosis on leaves",
            "Dark brown/black spots on berry skin ('measles' appearance)",
            "Sudden vine collapse (apoplexy) during hot summer days",
            "Internal wood showing brown streaks or white spongy rot",
        ],
        "treatment": [
            "No curative treatment once wood is infected",
            "Prune out infected wood at least 30 cm below visible discoloration",
            "Paint pruning wounds immediately with wound sealant or Trichoderma-based products",
            "Remove and destroy vines with severe systemic infection",
        ],
        "prevention": [
            "Use double-pruning technique to avoid large fresh wounds",
            "Apply wound protectant within 30 minutes of every pruning cut",
            "Always prune during dry weather to reduce spore germination risk",
            "Disinfect pruning tools between every vine with 70 % alcohol or bleach",
        ],
        "severity": "High",
    },

    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "display_name": "Grape Leaf Blight (Isariopsis Leaf Spot)",
        "plant": "Grape",
        "description": (
            "Caused by Pseudocercospora vitis. Produces angular dark spots on leaves, "
            "particularly prevalent in warm, humid climates."
        ),
        "symptoms": [
            "Dark brown to reddish-brown angular spots on the upper leaf surface",
            "Gray sporulation visible on the lower leaf surface",
            "Severe defoliation weakening vines and reducing fruit maturity",
            "Symptoms mainly appear in mid to late growing season",
        ],
        "treatment": [
            "Apply copper-based fungicides or mancozeb at first symptom appearance",
            "Repeat applications every 10–14 days during humid periods",
            "Remove and destroy all fallen infected leaves from the vineyard floor",
        ],
        "prevention": [
            "Manage the canopy (shoot positioning, leaf removal) for maximum ventilation",
            "Avoid overhead irrigation and waterlogged soil conditions",
            "Apply preventive copper sprays before rainy periods",
            "Scout vines weekly from mid-summer onward",
        ],
        "severity": "Medium",
    },

    "Grape___healthy": {
        "display_name": "Healthy Grape",
        "plant": "Grape",
        "description": "The grape leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Monitor for downy mildew and powdery mildew during humid weather",
            "Maintain balanced vine nutrition and controlled canopy",
            "Perform annual dormant pruning and apply wound protectant",
            "Keep vineyard floor well-managed to reduce disease inoculum",
        ],
        "severity": "None",
    },

    # ═══════════════════════════════════════════════════════════ ORANGE  ════
    "Orange___Haunglongbing_(Citrus_greening)": {
        "display_name": "Citrus Greening (HLB / Huanglongbing)",
        "plant": "Orange / Citrus",
        "description": (
            "The most destructive citrus disease worldwide. Caused by the bacterium "
            "Candidatus Liberibacter asiaticus, spread by the Asian citrus psyllid. "
            "No cure exists; infected trees decline and die within years."
        ),
        "symptoms": [
            "Asymmetric yellow blotching on leaves (unlike uniform nutritional deficiency)",
            "Lopsided, bitter, unusable fruit that stays green at the base",
            "Progressive twig dieback and canopy thinning",
            "Small, dark, aborted seeds inside affected fruit",
        ],
        "treatment": [
            "No cure — infected trees MUST be removed and immediately destroyed",
            "Control Asian citrus psyllid vector with systemic insecticides (imidacloprid soil drench)",
            "Apply micronutrient foliar sprays to slow decline in valuable trees (temporary only)",
            "Report suspected HLB to your local agriculture department immediately",
        ],
        "prevention": [
            "Use only certified, disease-free nursery stock when planting",
            "Implement aggressive psyllid management with regular insecticide programs",
            "Inspect all new planting material before introducing to the orchard",
            "Quarantine tools and equipment when moving between orchards",
        ],
        "severity": "Critical",
    },

    # ════════════════════════════════════════════════════════════ PEACH  ════
    "Peach___Bacterial_spot": {
        "display_name": "Peach Bacterial Spot",
        "plant": "Peach",
        "description": (
            "Caused by Xanthomonas arboricola pv. pruni. Creates lesions on leaves, "
            "twigs, and fruit. Wet, windy springs favor rapid spread."
        ),
        "symptoms": [
            "Water-soaked angular lesions on leaves turning brown with a purple halo",
            "Shot-hole appearance as lesion centers dry out and fall out",
            "Sunken, dark, water-soaked pits and cracks on fruit surface",
            "Severe defoliation in wet growing seasons",
        ],
        "treatment": [
            "Apply copper hydroxide every 5–7 days during wet weather, starting at shuck split",
            "Oxytetracycline (where legally permitted) provides some bacterial suppression",
            "Remove and destroy all infected twigs and leaves promptly",
            "Never work in the orchard when foliage is wet — bacteria spread easily",
        ],
        "prevention": [
            "Plant resistant varieties (Contender, Redhaven, Harrow Beauty)",
            "Select planting sites with good air drainage and wind protection",
            "Use drip irrigation instead of overhead sprinklers",
            "Windbreaks reduce rain-driven bacterial spread between trees",
        ],
        "severity": "Medium",
    },

    "Peach___healthy": {
        "display_name": "Healthy Peach",
        "plant": "Peach",
        "description": "The peach leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Scout for brown rot from petal fall through harvest",
            "Apply dormant copper spray before bud swell each spring",
            "Remove and dispose of mummified fruit promptly",
            "Thin fruit to improve air circulation within the canopy",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════════ PEPPER  ════
    "Pepper,_bell___Bacterial_spot": {
        "display_name": "Bell Pepper Bacterial Spot",
        "plant": "Bell Pepper",
        "description": (
            "Caused by Xanthomonas euvesicatoria. A major disease in warm, "
            "humid pepper-growing regions causing significant yield and quality losses."
        ),
        "symptoms": [
            "Small water-soaked circular spots on leaves with yellow halo, turning brown",
            "Raised, blister-like spots on fruit surface that become brown and scabby",
            "Defoliation exposing fruit to sunscald in severe cases",
            "Shoot tip dieback under heavy bacterial pressure",
        ],
        "treatment": [
            "Apply copper hydroxide bactericide preventively and after every rain event",
            "Combining copper with mancozeb improves efficacy significantly",
            "Never work in the field when plants are wet — spread is rapid",
            "Remove and destroy infected plant material immediately",
        ],
        "prevention": [
            "Use only certified disease-free transplants or treat seed with hot water (50 °C, 30 min)",
            "Plant resistant varieties (Revolution, Aristotle, Ninja)",
            "Practice 2-year crop rotation away from all solanaceous crops",
            "Install drip irrigation and remove lower leaves to minimize soil splash",
        ],
        "severity": "High",
    },

    "Pepper,_bell___healthy": {
        "display_name": "Healthy Bell Pepper",
        "plant": "Bell Pepper",
        "description": "The bell pepper leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Monitor for aphids — they transmit destructive mosaic viruses",
            "Stake or cage plants to keep foliage off the soil",
            "Avoid over-fertilizing with nitrogen which promotes lush, disease-prone tissue",
            "Apply organic mulch to prevent soil splash onto lower leaves",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════════ POTATO  ════
    "Potato___Early_blight": {
        "display_name": "Potato Early Blight",
        "plant": "Potato",
        "description": (
            "Caused by Alternaria solani. Typically attacks older, stressed leaves first. "
            "Can also infect tubers, causing surface lesions at harvest."
        ),
        "symptoms": [
            "Dark brown 'target-board' spots with concentric rings on older lower leaves",
            "Yellow halo surrounding lesions",
            "Premature defoliation progressing from the bottom of the plant upward",
            "Sunken, dark, leathery lesions on tuber surface at harvest",
        ],
        "treatment": [
            "Apply chlorothalonil, mancozeb, or azoxystrobin fungicide at first symptom",
            "Spray every 7–10 days, especially after rain or heavy overnight dew",
            "Remove infected lower leaves by hand to slow upward spread",
            "Ensure adequate soil nitrogen — stressed, nutrient-deficient plants are most vulnerable",
        ],
        "prevention": [
            "Use certified, disease-free seed tubers",
            "Rotate potatoes with non-solanaceous crops for at least 2–3 years",
            "Maintain consistent soil moisture — avoid drought stress",
            "Choose resistant or tolerant varieties",
        ],
        "severity": "Medium",
    },

    "Potato___Late_blight": {
        "display_name": "Potato Late Blight",
        "plant": "Potato",
        "description": (
            "Caused by Phytophthora infestans — the pathogen responsible for the Irish Famine. "
            "The most destructive potato disease worldwide. Can destroy an entire crop "
            "within 7–10 days under cool, wet conditions."
        ),
        "symptoms": [
            "Water-soaked, pale green to brown lesions on leaf edges and tips",
            "White, fuzzy sporulation on undersides of leaves in humid/cool conditions",
            "Dark brown, greasy-looking rot rapidly spreading across leaves and stems",
            "Brown, reddish rot penetrating tubers inward from the skin",
        ],
        "treatment": [
            "Apply preventive fungicides (mancozeb, chlorothalonil) before symptoms appear",
            "Use curative systemic fungicides (metalaxyl, cymoxanil, fluopicolide) for active infections",
            "Kill haulm (tops) chemically or mechanically 2 weeks before harvest",
            "Harvest during dry conditions and handle tubers carefully to avoid wounds",
        ],
        "prevention": [
            "Plant certified, resistant varieties (Sarpo Mira, Cara, Defender)",
            "Use disease forecasting tools (BlightCast, Blight-Watch) to time sprays",
            "Practice strict 3+ year crop rotation in affected fields",
            "Ridge soil high around stems; avoid overhead irrigation",
        ],
        "severity": "Critical",
    },

    "Potato___healthy": {
        "display_name": "Healthy Potato",
        "plant": "Potato",
        "description": "The potato leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Scout weekly for late blight during cool (10–20 °C), wet weather",
            "Earth up soil high around stems to protect developing tubers",
            "Use only certified seed potatoes — never plant from store-bought tubers",
            "Ensure proper field drainage to prevent waterlogged soil",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════ RASPBERRY  ════
    "Raspberry___healthy": {
        "display_name": "Healthy Raspberry",
        "plant": "Raspberry",
        "description": "The raspberry leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Remove and destroy all old fruited canes immediately after harvest",
            "Scout for spur blight, cane blight, and anthracnose regularly",
            "Ensure excellent drainage and good between-row airflow",
            "Avoid planting near wild brambles which harbour disease inoculum",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════════ SOYBEAN ════
    "Soybean___healthy": {
        "display_name": "Healthy Soybean",
        "plant": "Soybean",
        "description": "The soybean leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Monitor for sudden death syndrome, frogeye leaf spot, and white mold",
            "Use SCN-resistant varieties in fields with soybean cyst nematode history",
            "Rotate with corn or small grains each year",
            "Scout from R1 through R6 growth stages for foliar diseases",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════════ SQUASH  ════
    "Squash___Powdery_mildew": {
        "display_name": "Squash Powdery Mildew",
        "plant": "Squash",
        "description": (
            "Caused by Podosphaera xanthii and Erysiphe cichoracearum. "
            "One of the most common cucurbit diseases worldwide; "
            "thrives in warm, dry weather with high humidity at night."
        ),
        "symptoms": [
            "White powdery fungal coating on upper and lower leaf surfaces",
            "Yellowing and browning of affected leaves",
            "Premature leaf death reduces photosynthesis and weakens the plant",
            "Reduced fruit size, sweetness, and shelf life",
        ],
        "treatment": [
            "Apply potassium bicarbonate, neem oil, or sulfur fungicide at first sign",
            "Systemic fungicides (triadimefon, myclobutanil) for severe infections",
            "Remove and dispose of heavily infected leaves immediately",
        ],
        "prevention": [
            "Plant resistant varieties (Butternut Supreme, Bush Delicata, Table Ace)",
            "Space plants widely to allow maximum air circulation",
            "Avoid excessive nitrogen fertilization which promotes susceptible lush growth",
            "Water at the base of plants — avoid wetting foliage, especially in the evening",
        ],
        "severity": "Medium",
    },

    # ══════════════════════════════════════════════════════ STRAWBERRY  ════
    "Strawberry___Leaf_scorch": {
        "display_name": "Strawberry Leaf Scorch",
        "plant": "Strawberry",
        "description": (
            "Caused by Diplocarpon earlianum. Creates dark purple spots that merge "
            "and give leaves a burned/scorched appearance."
        ),
        "symptoms": [
            "Irregular dark purple to reddish-purple spots on leaf surface",
            "Spots have no distinct margins — give a scorched or blighted appearance",
            "Severe infections cause complete browning and death of leaves",
            "Weakened plants with reduced runner and fruit production",
        ],
        "treatment": [
            "Apply captan or myclobutanil fungicide at first sign of disease",
            "Remove and destroy all infected leaves as soon as they are detected",
            "Renovate planting after harvest by mowing foliage and thinning runners",
        ],
        "prevention": [
            "Plant only certified disease-free runners",
            "Choose resistant varieties (Earliglow, Allstar, Honeoye)",
            "Renovate beds annually to remove inoculum buildup",
            "Use drip irrigation — avoid overhead watering",
        ],
        "severity": "Medium",
    },

    "Strawberry___healthy": {
        "display_name": "Healthy Strawberry",
        "plant": "Strawberry",
        "description": "The strawberry leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Monitor for Botrytis gray mold during humid, cloudy weather",
            "Remove old leaves and debris every spring before new growth",
            "Ensure raised beds or well-drained soil to prevent crown rot",
            "Renew planting every 3 years to maintain productivity",
        ],
        "severity": "None",
    },

    # ══════════════════════════════════════════════════════════ TOMATO  ════
    "Tomato___Bacterial_spot": {
        "display_name": "Tomato Bacterial Spot",
        "plant": "Tomato",
        "description": (
            "Caused by Xanthomonas species. A seed-borne and rain-splash-spread disease "
            "causing serious losses in warm, wet growing seasons."
        ),
        "symptoms": [
            "Small, water-soaked, circular spots on leaves with yellow halo",
            "Spots turn brown, dry, and papery with a greasy border",
            "Raised, scabby, dark spots on green fruit that become sunken when ripe",
            "Severe defoliation exposing fruit to sunscald",
        ],
        "treatment": [
            "Apply copper bactericide (copper hydroxide or copper octanoate) preventively",
            "Combine copper with mancozeb for improved bacteria suppression",
            "Remove infected leaves and debris from the field immediately",
            "Avoid working among wet plants — bacteria spread rapidly in water",
        ],
        "prevention": [
            "Use certified disease-free or hot-water-treated seed (50 °C for 25 minutes)",
            "Plant resistant varieties (Plum Regal, Shanty, Fletcher)",
            "Rotate tomatoes with non-solanaceous crops for 2+ years",
            "Drip irrigate and mulch to prevent soil splash",
        ],
        "severity": "High",
    },

    "Tomato___Early_blight": {
        "display_name": "Tomato Early Blight",
        "plant": "Tomato",
        "description": (
            "Caused by Alternaria solani. Attacks older leaves first and moves "
            "upward. Also causes 'collar rot' on young transplants."
        ),
        "symptoms": [
            "Dark brown concentric 'bull's-eye' target spots on lower, older leaves",
            "Yellow halo surrounding lesions",
            "Premature leaf yellowing and defoliation from the bottom up",
            "Dark, sunken, leathery lesions on fruit near the stem end",
        ],
        "treatment": [
            "Apply chlorothalonil, mancozeb, or copper fungicide at first sign",
            "Spray every 7–10 days; increase frequency to every 5 days in wet weather",
            "Remove infected lower leaves to slow disease progression",
            "Side-dress with nitrogen if plants are pale — stressed plants are most vulnerable",
        ],
        "prevention": [
            "Rotate tomatoes with non-solanaceous crops for 2–3 years",
            "Stake or cage plants to keep foliage off the soil",
            "Mulch heavily to prevent soil splash inoculum",
            "Use drip irrigation; water early morning if overhead irrigation is used",
        ],
        "severity": "Medium",
    },

    "Tomato___Late_blight": {
        "display_name": "Tomato Late Blight",
        "plant": "Tomato",
        "description": (
            "Caused by Phytophthora infestans — same pathogen as potato late blight. "
            "Can destroy an entire tomato field within days under cool, wet conditions."
        ),
        "symptoms": [
            "Large, water-soaked, pale greenish to brown lesions on leaves and stems",
            "White, fuzzy sporulation on leaf undersides and stems in humid weather",
            "Rapid dark brown, greasy rot spreading across the entire plant",
            "Brown, firm rot on green fruit with a rough, marbled appearance",
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, mancozeb, or copper) preventively",
            "Use curative systemic fungicides (cymoxanil, fluopicolide, metalaxyl) for active outbreaks",
            "Remove and bag infected plants immediately — do not compost",
            "Destroy all crop debris after final harvest",
        ],
        "prevention": [
            "Plant resistant varieties (Mountain Magic, Defiant, Iron Lady)",
            "Avoid planting near potatoes — both crops share the same pathogen",
            "Ensure excellent air drainage in planting site selection",
            "Monitor disease forecasting models during cool, wet periods",
        ],
        "severity": "Critical",
    },

    "Tomato___Leaf_Mold": {
        "display_name": "Tomato Leaf Mold",
        "plant": "Tomato",
        "description": (
            "Caused by Passalora fulva (formerly Fulvia fulva). "
            "Common in greenhouse and high-tunnel production where humidity is high."
        ),
        "symptoms": [
            "Pale greenish-yellow spots on upper leaf surface",
            "Olive-green to grayish-purple velvety mold growth on leaf undersides",
            "Infected leaves curl upward and die prematurely",
            "Rarely infects fruit, but causes blossom end rot in severe cases",
        ],
        "treatment": [
            "Apply copper-based or chlorothalonil fungicide at first appearance",
            "Improve greenhouse ventilation immediately to lower humidity below 85 %",
            "Remove and destroy all infected leaves and plant material",
        ],
        "prevention": [
            "Maintain greenhouse/tunnel relative humidity below 85 % at all times",
            "Space plants adequately; use vertical training to improve air circulation",
            "Plant resistant varieties (Jasper, Geronimo, Arbason)",
            "Avoid excess nitrogen — promotes dense, susceptible canopy",
        ],
        "severity": "Medium",
    },

    "Tomato___Septoria_leaf_spot": {
        "display_name": "Tomato Septoria Leaf Spot",
        "plant": "Tomato",
        "description": (
            "Caused by Septoria lycopersici. One of the most common tomato foliar diseases "
            "in humid, wet seasons. Rarely affects fruit directly but causes severe defoliation."
        ),
        "symptoms": [
            "Numerous small, circular spots with dark brown borders and grayish-white centers",
            "Tiny, dark fungal bodies (pycnidia) visible in spot centers with a hand lens",
            "Rapid yellowing and death of infected leaves",
            "Defoliation from the bottom of the plant upward, exposing fruit to sunscald",
        ],
        "treatment": [
            "Apply copper, chlorothalonil, or mancozeb fungicide at first sign",
            "Spray every 7 days in wet weather — disease spreads rapidly by water splash",
            "Remove all infected lower leaves and dispose of them — do not compost",
        ],
        "prevention": [
            "Rotate tomatoes away from solanaceous crops for 2–3 years",
            "Mulch heavily around plants to prevent spore splash from soil",
            "Stake or cage plants and remove suckers to improve air circulation",
            "Use drip irrigation; avoid wetting foliage",
        ],
        "severity": "Medium",
    },

    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "display_name": "Tomato Spider Mites (Two-Spotted)",
        "plant": "Tomato",
        "description": (
            "Caused by Tetranychus urticae (a pest, not a fungus). "
            "Thrives in hot, dry conditions. Heavy infestations can defoliate plants rapidly."
        ),
        "symptoms": [
            "Fine, stippled yellow-bronze speckling on upper leaf surface",
            "Fine silken webbing on leaf undersides and between leaves",
            "Leaves yellow, bronze, and drop prematurely under heavy infestation",
            "Tiny moving dots (mites) visible on leaf undersides with a magnifying glass",
        ],
        "treatment": [
            "Apply insecticidal soap, neem oil, or horticultural oil to leaf undersides",
            "Use miticides (abamectin, bifenazate, spiromesifen) for severe infestations",
            "Introduce predatory mites (Phytoseiulus persimilis) for biological control",
            "Spray forcefully with water to dislodge mite colonies",
        ],
        "prevention": [
            "Monitor plants weekly, especially during hot, dry weather",
            "Avoid broad-spectrum insecticides that kill natural predators of mites",
            "Maintain adequate soil moisture — stressed plants attract higher mite populations",
            "Remove and destroy heavily infested plant material",
        ],
        "severity": "Medium",
    },

    "Tomato___Target_Spot": {
        "display_name": "Tomato Target Spot",
        "plant": "Tomato",
        "description": (
            "Caused by Corynespora cassiicola. A foliar disease that also infects stems "
            "and fruit. Increasing in prevalence worldwide."
        ),
        "symptoms": [
            "Brown spots with concentric rings (target pattern) on leaves",
            "Spots may have a yellow halo and eventually enlarge and merge",
            "Dark brown circular spots on fruit with a watersoaked margin",
            "Stem lesions leading to plant lodging under severe infection",
        ],
        "treatment": [
            "Apply fungicides (chlorothalonil, azoxystrobin, or difenoconazole) at first sign",
            "Spray every 7–14 days during warm, humid weather",
            "Destroy infected debris after harvest",
        ],
        "prevention": [
            "Use crop rotation with non-solanaceous crops",
            "Stake/cage plants to improve airflow through the canopy",
            "Apply mulch to prevent rain splash of soil inoculum",
            "Scout regularly from early fruit set onward",
        ],
        "severity": "Medium",
    },

    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "plant": "Tomato",
        "description": (
            "A Begomovirus transmitted exclusively by the whitefly Bemisia tabaci. "
            "One of the most devastating tomato diseases in tropical and subtropical regions. "
            "No cure exists once the plant is infected."
        ),
        "symptoms": [
            "Severe upward curling and cupping of young leaves",
            "Intense yellowing of leaf margins and interveinal areas",
            "Stunted, bushy plant growth with shortened internodes",
            "Drastically reduced fruit set — infected plants rarely produce marketable fruit",
        ],
        "treatment": [
            "No cure — remove and destroy infected plants immediately to prevent spread",
            "Apply insecticides (imidacloprid, spirotetramat, thiamethoxam) to control whitefly vectors",
            "Use yellow sticky traps to monitor and reduce whitefly populations",
            "Apply reflective mulches to disorient whiteflies",
        ],
        "prevention": [
            "Plant TYLCV-resistant varieties (Shanty, Hazera 3017, Tyking, Dynasty)",
            "Use insect-proof netting (50-mesh) in nurseries and greenhouses",
            "Establish nurseries far from infected commercial fields",
            "Inspect transplants carefully — never use transplants showing symptoms",
        ],
        "severity": "Critical",
    },

    "Tomato___Tomato_mosaic_virus": {
        "display_name": "Tomato Mosaic Virus (ToMV)",
        "plant": "Tomato",
        "description": (
            "Caused by Tomato mosaic virus (ToMV), a Tobamovirus. "
            "Highly stable in soil and on tools. Spreads mechanically by contact. "
            "Can persist in dried plant material for years."
        ),
        "symptoms": [
            "Light and dark green mosaic mottling pattern on leaves",
            "Leaf distortion, puckering, and fern-like leaf narrowing",
            "Internal browning of fruit wall (brown discoloration inside fruit)",
            "Stunted plant growth and reduced yield",
        ],
        "treatment": [
            "No cure — remove and destroy infected plants promptly",
            "Disinfect all tools, hands, and equipment with 10 % bleach solution or 70 % alcohol",
            "Wash hands thoroughly before and after handling plants",
        ],
        "prevention": [
            "Use certified virus-free, ToMV-indexed seed",
            "Plant resistant varieties with Tm-2² resistance gene",
            "Do not use tobacco products near tomato plants — ToMV is related to tobacco mosaic virus",
            "Dip tools in disinfectant between every plant when suckering or pruning",
        ],
        "severity": "High",
    },

    "Tomato___healthy": {
        "display_name": "Healthy Tomato",
        "plant": "Tomato",
        "description": "The tomato leaf appears healthy with no visible disease symptoms.",
        "symptoms": ["No disease symptoms detected"],
        "treatment": ["No treatment required at this time"],
        "prevention": [
            "Scout twice weekly from transplanting through harvest",
            "Stake or cage plants; remove suckers to improve airflow",
            "Rotate with non-solanaceous crops for at least 2 years",
            "Use drip irrigation and mulch to prevent soil splash",
        ],
        "severity": "None",
    },
}


def get_disease_info(class_name: str) -> dict:
    if class_name in DISEASE_INFO:
        return DISEASE_INFO[class_name]

    return {
        "display_name": class_name.replace("_", " ").replace("  ", " "),
        "plant": "Unknown Plant",
        "description": (
            "This plant condition was not confidently recognized. "
            "The image has been saved for expert review and model retraining."
        ),
        "symptoms": [
            "Unidentified lesions or discoloration detected",
            "Further expert diagnosis recommended",
        ],
        "treatment": [
            "Consult a local agricultural extension officer or plant pathologist",
            "Submit a sample to a certified plant disease diagnostic laboratory",
            "Isolate affected plants to prevent possible spread",
        ],
        "prevention": [
            "Maintain good general crop sanitation practices",
            "Monitor plants regularly for early symptom detection",
        ],
        "severity": "Unknown",
    }
