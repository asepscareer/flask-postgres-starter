from flask import Flask
from app.core.config import config_by_name
from app.core.extensions import db, migrate, ma, swagger
from app.utils.response import error_response

def create_app(config_name: str) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)
    swagger.init_app(app)

    with app.app_context():
        from app.api.user_routes import user_bp
        app.register_blueprint(user_bp, url_prefix='/api/v1/users')

        @app.errorhandler(404)
        def not_found_error(error):
            return error_response('Resource not found', 404)

        @app.errorhandler(500)
        def internal_error(error):
            return error_response('An internal error occurred', 500)

    return app