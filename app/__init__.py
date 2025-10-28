from flask import Flask
from flask_cors import CORS
from app.database.database import create_tables
from app.controllers.auth import jwt
from app.controllers.category import create_default_categories

def create_app():
    app = Flask(__name__)
    app.config["JWT_SECRET_KEY"] = "HomeBudgetAppSecretKey"
    CORS(app)

    jwt.init_app(app)

    with app.app_context():
        from app.main.routes import routes_bp
        create_tables()

        app.register_blueprint(routes_bp)

        create_default_categories()

    return app