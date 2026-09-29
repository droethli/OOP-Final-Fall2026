"""Colorado trail guide web application."""

from flask import Flask, abort, render_template, request

from .repository import JsonTrailRepository
from .service import TrailCatalog


def create_app(repository=None):
    """Create the web app with an interchangeable trail data source."""
    app = Flask(__name__)
    catalog = TrailCatalog(repository or JsonTrailRepository())

    @app.get("/")
    def home():
        query = request.args.get("q", "").strip()[:100]
        difficulty = request.args.get("difficulty", "all")
        sort = request.args.get("sort", "featured")
        trails = catalog.find(query=query, difficulty=difficulty, sort=sort)
        return render_template(
            "home.html", trails=trails, query=query,
            difficulty=difficulty, sort=sort, total=len(trails),
        )

    @app.get("/trails/<slug>")
    def trail_detail(slug):
        trail = catalog.get(slug)
        if trail is None:
            abort(404)
        return render_template("trail.html", trail=trail)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app
