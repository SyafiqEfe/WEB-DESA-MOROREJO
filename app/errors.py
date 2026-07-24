from flask import Blueprint, render_template
from flask_wtf.csrf import CSRFError


errors_bp = Blueprint("errors", __name__)


def register_error_handlers(app):
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(403)
    def forbidden(error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(500)
    def internal_server_error(error):
        return render_template("errors/500.html"), 500

    @app.errorhandler(CSRFError)
    def handle_csrf_error(error):
        return render_template("errors/403.html", description=error.description), 403
