from datetime import datetime
from flask import Flask, request, url_for


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    from app.routes.main import main_bp
    app.register_blueprint(main_bp)

    @app.context_processor
    def inject_global_data():
        site_url = app.config.get("SITE_URL", "").rstrip("/")

        canonical_url = (
            f"{site_url}{request.path}"
            if site_url
            else None
        )

        social_image_url = (
            f"{site_url}{url_for('static', filename='images/hero-tech-team.jpg')}"
            if site_url
            else None
        )

        return {
            "current_year": datetime.now().year,
            "site_url": site_url,
            "canonical_url": canonical_url,
            "social_image_url": social_image_url,
        }

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404

    return app


from flask import render_template
