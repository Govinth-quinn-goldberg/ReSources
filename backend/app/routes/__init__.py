from app.routes.auth import auth_bp
# from app.routes import auth_bp
# from flask_sqlalchemy import SQLAlchemy

# app.register_blueprint(auth_bp)
# def create_app():
#     app = Flask(__name__)
#     app.config.from_object("config.Config")

#     db.init_app(app)
#     migrate.init_app(app, db)
#     jwt.init_app(app)
#     CORS(app)

#     from app import models
#     from app.routes import auth_bp

#     app.register_blueprint(auth_bp)

#     return app