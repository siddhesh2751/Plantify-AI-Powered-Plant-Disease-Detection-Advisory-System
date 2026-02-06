import os
from datetime import datetime
from rag_engine import generate_advice
from werkzeug.utils import secure_filename
# from rag_utils import generate_rag_response

# from ollama import Ollama
# from ollama import generate

from rag_utils_local import generate_rag_response


from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user,
    UserMixin
)
from werkzeug.security import generate_password_hash, check_password_hash

from config import Config
from model_loader import model, CLASS_NAMES
from predict_utils import predict_disease

# 🔥 IMPORT SINGLE DB INSTANCE + MODELS
from app.models import db, DiseaseSolution


# ---------------- APP SETUP ---------------- #
app = Flask(__name__)
app.config.from_object(Config)

# Initialize DB (ONLY ONCE, CORRECT WAY)
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'


# ---------------- USER & PREDICTION MODELS ---------------- #
class User(UserMixin, db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)


class Prediction(db.Model):
    __tablename__ = "prediction"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    image = db.Column(db.String(200))
    crop = db.Column(db.String(100))
    disease = db.Column(db.String(100))
    confidence = db.Column(db.Float)
    date = db.Column(db.DateTime, default=datetime.utcnow)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------- ROUTES ---------------- #

@app.route('/')
def index():
    return render_template('index.html')


# ---------- REGISTER ---------- #
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        hashed_pw = generate_password_hash(request.form['password'])

        # prevent duplicate email
        if User.query.filter_by(email=request.form['email']).first():
            flash('Email already registered')
            return redirect(url_for('register'))

        user = User(
            username=request.form['username'],
            email=request.form['email'],
            password_hash=hashed_pw
        )

        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Please login.')
        return redirect(url_for('login'))

    return render_template('register.html')


# ---------- LOGIN ---------- #
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()

        if user and check_password_hash(
            user.password_hash,
            request.form['password']
        ):
            login_user(user)
            return redirect(url_for('dashboard'))

        flash('Invalid email or password')

    return render_template('login.html')


# ---------- LOGOUT ---------- #
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


# ---------- DASHBOARD ---------- #
@app.route('/dashboard')
@login_required
def dashboard():
    predictions = (
        Prediction.query
        .filter_by(user_id=current_user.id)
        .order_by(Prediction.date.desc())
        .all()
    )

    return render_template(
        'dashboard.html',
        predictions=predictions
    )

@app.route('/about')
def about():
    return render_template('about.html')

# ---------- PREDICTION ---------- #
@app.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    if request.method == 'POST':
        image = request.files.get('image')

        if not image:
            flash("No image uploaded")
            return redirect(url_for('predict'))

        # Save uploaded image
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], image.filename)
        image.save(image_path)

        # 🔥 CNN MODEL PREDICTION
        label, confidence = predict_disease(model, image_path, CLASS_NAMES)
        crop, disease = label.split("___")

        # 🔍 Fetch solution from DB
        solution = DiseaseSolution.query.filter_by(class_name=label).first()

        # 🤖 Llama3 RAG Explanation
        try:
            from rag_utils_local import generate_rag_response
            rag_response = generate_rag_response(crop, disease, solution)
        except Exception as e:
            print("RAG error:", e)
            rag_response = (
                "AI explanation is temporarily unavailable. "
                "Please refer to the treatment and prevention steps above."
            )

        # 💾 Save prediction history
        pred = Prediction(
            user_id=current_user.id,
            image=image.filename,
            crop=crop,
            disease=disease,
            confidence=confidence
        )
        db.session.add(pred)
        db.session.commit()

        # 🖥 Render result page
        return render_template(
            'result.html',
            crop=crop,
            disease=disease,
            confidence=round(confidence * 100, 2),
            image=image.filename,
            solution=solution,
            rag_response=rag_response
        )

    return render_template('predict.html')



# ---------------- RUN ---------------- #
if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    with app.app_context():
        db.create_all()

    app.run(debug=True)

    # This disease affects tomato crops and can reduce yield if untreated. Farmers should remove infected plants early and apply recommended treatments. Preventive practices such as crop rotation and disease-free seeds help reduce future outbreaks.
