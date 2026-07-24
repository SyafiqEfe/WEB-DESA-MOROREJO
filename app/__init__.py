from flask import Flask

from app.config import DevelopmentConfig, ProductionConfig, TestingConfig
from app.extensions import configure_logging, csrf, db, login_manager, migrate
from app.errors import register_error_handlers
from app.public.routes import public_bp
from app.auth.routes import auth_bp
from app.admin.routes import admin_bp


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    config_name = config_name or "development"

    if config_name == "production":
        app.config.from_object(ProductionConfig)
    elif config_name == "testing":
        app.config.from_object(TestingConfig)
    else:
        app.config.from_object(DevelopmentConfig)

    app.config.from_pyfile("config.py", silent=True)

    register_extensions(app)
    register_blueprints(app)
    register_error_handlers(app)
    register_context_processors(app)

    return app


def register_extensions(app: Flask) -> None:
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)
    configure_logging(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"
    login_manager.session_protection = "strong"


def register_blueprints(app: Flask) -> None:
    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(admin_bp, url_prefix="/admin")


def register_context_processors(app: Flask) -> None:
    @app.context_processor
    def inject_current_year() -> dict[str, int]:
        from datetime import datetime

        return {"current_year": datetime.utcnow().year}
