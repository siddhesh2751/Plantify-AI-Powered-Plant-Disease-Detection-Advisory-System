from main import app
from app.models import db, DiseaseSolution

def add_solution(class_name, crop, disease, cause, treatment, prevention):
    exists = DiseaseSolution.query.filter_by(class_name=class_name).first()
    if exists:
        return

    sol = DiseaseSolution(
        class_name=class_name,
        crop=crop,
        disease=disease,
        cause=cause,
        treatment=treatment,
        prevention=prevention
    )
    db.session.add(sol)


with app.app_context():
    db.create_all()

    # ---------------- APPLE ----------------
    add_solution(
        "Apple___Apple_scab", "Apple", "Apple Scab",
        "Fungal disease caused by Venturia inaequalis.",
        "Apply fungicides|Remove infected leaves|Prune trees",
        "Use resistant varieties|Ensure air circulation|Clean fallen leaves"
    )

    add_solution(
        "Apple___Black_rot", "Apple", "Black Rot",
        "Fungal infection affecting fruit and branches.",
        "Remove infected fruits|Apply fungicide|Prune affected areas",
        "Proper pruning|Remove mummified fruits|Tree sanitation"
    )

    add_solution(
        "Apple___Cedar_apple_rust", "Apple", "Cedar Apple Rust",
        "Fungal disease requiring cedar trees as host.",
        "Apply rust fungicides|Remove nearby cedar trees",
        "Plant resistant cultivars|Avoid proximity to cedar trees"
    )

    add_solution(
        "Apple___healthy", "Apple", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Maintain good orchard management"
    )

    # ---------------- BLUEBERRY ----------------
    add_solution(
        "Blueberry___healthy", "Blueberry", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Proper irrigation and nutrition"
    )

    # ---------------- CHERRY ----------------
    add_solution(
        "Cherry___Powdery_mildew", "Cherry", "Powdery Mildew",
        "Fungal disease causing white powdery spots.",
        "Apply sulfur fungicide|Remove infected leaves",
        "Ensure air circulation|Avoid overhead watering"
    )

    add_solution(
        "Cherry___healthy", "Cherry", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Regular pruning and monitoring"
    )

    # ---------------- CORN ----------------
    add_solution(
        "Corn___Cercospora_leaf_spot", "Corn", "Cercospora Leaf Spot",
        "Fungal infection causing leaf lesions.",
        "Apply fungicide|Remove crop debris",
        "Crop rotation|Resistant varieties"
    )

    add_solution(
        "Corn___Common_rust", "Corn", "Common Rust",
        "Fungal disease producing rust-colored pustules.",
        "Apply fungicide|Early disease monitoring",
        "Plant resistant hybrids|Timely sowing"
    )

    add_solution(
        "Corn___Northern_Leaf_Blight", "Corn", "Northern Leaf Blight",
        "Fungal disease affecting leaves.",
        "Apply fungicide|Remove infected plants",
        "Crop rotation|Resistant hybrids"
    )

    add_solution(
        "Corn___healthy", "Corn", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Balanced fertilization"
    )

    # ---------------- GRAPE ----------------
    add_solution(
        "Grape___Black_rot", "Grape", "Black Rot",
        "Fungal disease affecting fruits and leaves.",
        "Apply fungicide|Remove infected berries",
        "Pruning|Good air circulation"
    )

    add_solution(
        "Grape___Esca_(Black_Measles)", "Grape", "Esca (Black Measles)",
        "Complex fungal trunk disease.",
        "Remove infected vines|Improve soil health",
        "Avoid vine stress|Sanitize pruning tools"
    )

    add_solution(
        "Grape___Leaf_blight", "Grape", "Leaf Blight",
        "Fungal disease causing leaf browning.",
        "Apply fungicide|Remove infected leaves",
        "Proper spacing|Field sanitation"
    )

    add_solution(
        "Grape___healthy", "Grape", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Regular vineyard monitoring"
    )

    # ---------------- ORANGE ----------------
    add_solution(
        "Orange___Haunglongbing", "Orange", "Huanglongbing (Citrus Greening)",
        "Bacterial disease spread by psyllids.",
        "Remove infected trees|Control insect vectors",
        "Use disease-free seedlings|Vector control"
    )

    # ---------------- PEACH ----------------
    add_solution(
        "Peach___Bacterial_spot", "Peach", "Bacterial Spot",
        "Bacterial infection causing leaf spots.",
        "Apply copper sprays|Remove infected leaves",
        "Resistant varieties|Avoid overhead irrigation"
    )

    add_solution(
        "Peach___healthy", "Peach", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Proper orchard hygiene"
    )

    # ---------------- PEPPER ----------------
    add_solution(
        "Pepper___Bacterial_spot", "Pepper", "Bacterial Spot",
        "Bacterial disease causing leaf lesions.",
        "Apply copper fungicide|Remove infected plants",
        "Crop rotation|Disease-free seeds"
    )

    add_solution(
        "Pepper___healthy", "Pepper", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Balanced nutrition"
    )

    # ---------------- POTATO ----------------
    add_solution(
        "Potato___Early_blight", "Potato", "Early Blight",
        "Fungal disease affecting older leaves.",
        "Apply fungicide|Remove infected leaves",
        "Crop rotation|Proper spacing"
    )

    add_solution(
        "Potato___Late_blight", "Potato", "Late Blight",
        "Severe fungal disease affecting leaves and tubers.",
        "Apply fungicide|Destroy infected plants",
        "Use certified seeds|Avoid wet conditions"
    )

    add_solution(
        "Potato___healthy", "Potato", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Good soil drainage"
    )

    # ---------------- OTHERS ----------------
    add_solution(
        "Raspberry___healthy", "Raspberry", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Pruning and monitoring"
    )

    add_solution(
        "Soybean___healthy", "Soybean", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Crop rotation"
    )

    add_solution(
        "Squash___Powdery_mildew", "Squash", "Powdery Mildew",
        "Fungal disease causing white powdery coating.",
        "Apply fungicide|Remove infected leaves",
        "Ensure air circulation"
    )

    add_solution(
        "Strawberry___Leaf_scorch", "Strawberry", "Leaf Scorch",
        "Fungal disease causing leaf browning.",
        "Remove infected leaves|Apply fungicide",
        "Proper spacing|Clean fields"
    )

    add_solution(
        "Strawberry___healthy", "Strawberry", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Good irrigation practices"
    )

    # ---------------- TOMATO ----------------
    tomato_diseases = [
        ("Tomato___Bacterial_spot", "Bacterial Spot"),
        ("Tomato___Early_blight", "Early Blight"),
        ("Tomato___Late_blight", "Late Blight"),
        ("Tomato___Leaf_Mold", "Leaf Mold"),
        ("Tomato___Septoria_leaf_spot", "Septoria Leaf Spot"),
        ("Tomato___Spider_mites", "Spider Mites"),
        ("Tomato___Target_Spot", "Target Spot"),
        ("Tomato___Yellow_Leaf_Curl_Virus", "Yellow Leaf Curl Virus"),
        ("Tomato___mosaic_virus", "Mosaic Virus"),
    ]

    for cls, name in tomato_diseases:
        add_solution(
            cls, "Tomato", name,
            "Disease affecting tomato plants.",
            "Apply recommended treatment|Remove infected parts",
            "Use resistant varieties|Maintain hygiene"
        )

    add_solution(
        "Tomato___healthy", "Tomato", "Healthy",
        "No disease detected.",
        "No treatment required",
        "Balanced fertilization"
    )

    db.session.commit()
    print("✅ ALL disease solutions seeded successfully")
