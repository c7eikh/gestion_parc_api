from flask import Flask
from flask_jwt_extended import JWTManager
from config import Config
from database import db
from routes.auth import auth_bp

from models.user import User
from models.equipement import Equipement
from models.intervention import Intervention
from routes.equipement import equipement_bp

app = Flask(__name__)
app.config.from_object(Config)

app.config["JWT_SECRET_KEY"] = "ma_cle_secrete"
db.init_app(app)
jwt = JWTManager(app)

app.register_blueprint(auth_bp)

@app.route("/")
def home():
    return {"message": "API Gestion Parc fonctionne avec succès."}

app.register_blueprint(
    equipement_bp,
    url_prefix="/api/equipments"
)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)