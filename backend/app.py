
from flask import Flask
from flask_cors import CORS
from models import db
from routes import api

def create_app():
    app = Flask(__name__)

    # 🔹 Basic Config
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # 🔹 Enable CORS (for React frontend)
    CORS(app)

    # 🔹 Initialize Database
    db.init_app(app)

    # 🔹 Register API Blueprint
    app.register_blueprint(api)

    # 🔹 Create DB tables
    with app.app_context():
        db.create_all()

    return app


# 🔹 App Entry Point
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)