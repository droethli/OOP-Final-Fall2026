"""Colorado Trail Guide Flask application."""

from flask import Flask, abort, render_template, request

from .combined_repository import CombinedTrailRepository
from .cotrex_repository import CotrexTrailRepository, DEFAULT_COTREX_PATH
from .featured_routes_repository import (
    FeaturedHikingRouteRepository, DEFAULT_FEATURED_ROUTES_PATH,
)
from .repository import JsonTrailRepository, TrailRepository
from .service import TrailCatalog

PAGE_SIZE = 25


def create_app(repository: TrailRepository | None = None) -> Flask:
    """Build a trail guide using sourced routes and available COTREX segments.

    Dependency injection allows tests to supply their own repository. No
    production data is fetched over the network when the Flask app starts.
    """
    app = Flask(__name__)
    if repository is None:
        repositories: list[TrailRepository] = []
        if DEFAULT_FEATURED_ROUTES_PATH.is_file():
            repositories.append(FeaturedHikingRouteRepository())
        if DEFAULT_COTREX_PATH.is_file():
            repositories.append(CotrexTrailRepository())
        repository = (CombinedTrailRepository(repositories)
                      if repositories else JsonTrailRepository())

    catalog = TrailCatalog(repository)

    @app.get("/")
    def home():
        query = request.args.get("q", "").strip()[:100]
        difficulty = request.args.get("difficulty", "all")
        sort = request.args.get("sort", "featured")
        kind = request.args.get("kind", "all")
        route_type = request.args.get("route_type", "all")
        page = max(1, request.args.get("page", default=1, type=int))
        matches = catalog.find(query=query, difficulty=difficulty, sort=sort,
                               kind=kind, route_type=route_type)
        total = len(matches)
        pages = max(1, (total + PAGE_SIZE - 1) // PAGE_SIZE)
        page = min(page, pages)
        trails = matches[(page - 1) * PAGE_SIZE:page * PAGE_SIZE]
        return render_template(
            "home.html", trails=trails, query=query, difficulty=difficulty,
            sort=sort, kind=kind, route_type=route_type, total=total,
            page=page, pages=pages, summary=catalog.summary(),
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
