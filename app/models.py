from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class DiseaseSolution(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    class_name = db.Column(db.String(100), unique=True, nullable=False)

    crop = db.Column(db.String(50), nullable=False)
    disease = db.Column(db.String(100), nullable=False)
    cause = db.Column(db.Text, nullable=False)

    treatment = db.Column(db.Text, nullable=False)
    prevention = db.Column(db.Text, nullable=False)

    supplements = db.relationship("Supplement", backref="disease", lazy=True)

    def treatment_list(self):
        return self.treatment.split("|")

    def prevention_list(self):
        return self.prevention.split("|")


class Supplement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    link = db.Column(db.String(300))

    disease_id = db.Column(db.Integer, db.ForeignKey("disease_solution.id"))
