"""
Application entry point.

Run with:  python app.py
"""

import os

from flask import Flask, render_template
from flask_login import LoginManager
from datetime import timedelta

from config import Config
from models import db


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    app.config["REMEMBER_COOKIE_DURATION"] = timedelta(
        days=config_class.REMEMBER_COOKIE_DURATION_DAYS
    )

    # Make sure the instance/ folder (where the SQLite file lives) exists.
    os.makedirs(app.instance_path, exist_ok=True)

    # --- Extensions ----------------------------------------------------
    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "error"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        from models.user import User

        return db.session.get(User, int(user_id))

    # --- Blueprints ------------------------------------------------------
    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.game import game_bp
    from routes.dashboard import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(game_bp)
    app.register_blueprint(dashboard_bp)

    # --- Error handlers ----------------------------------------------------
    # Never leak raw stack traces to normal users.
    @app.errorhandler(404)
    def not_found(error):
        return render_template("errors.html", code=404, message="Page not found."), 404

    @app.errorhandler(403)
    def forbidden(error):
        return render_template("errors.html", code=403, message="Access denied."), 403

    @app.errorhandler(500)
    def server_error(error):
        db.session.rollback()
        return (
            render_template(
                "errors.html", code=500, message="Something went wrong on our end."
            ),
            500,
        )

    # --- Database --------------------------------------------------------
    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=app.config.get("DEBUG", True))
