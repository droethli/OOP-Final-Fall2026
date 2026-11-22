# Complete hiking routes + COTREX trail segments

This is an **initial curated catalog**, not a statewide download of every complete hiking route.

## What is included

- `trailguide/data/featured_hiking_routes.json`: **26 sourced hiking itineraries**, manually recorded from [Colorado Trail Explorer (COTREX)](https://trails.colorado.gov/featured-routes) featured-route pages on **2026-11-05**. Each includes its original COTREX link, published route length, ascent, difficulty and route shape. `Difficult` on the source site is displayed as `Hard` to match the project's existing three difficulty choices.
- `trailguide/data/cotrex_hiking_segments.json`: your existing locally downloaded **30,340 GIS trail segments**, if available. It is **not** included in this patch and is not modified. Those records generally have *no* complete-hike distance, difficulty, ascent or route shape.
- `FeaturedHikingRouteAdapter`, `CotrexTrailAdapter`: translate the two source formats into `Trail` domain objects (Adapter pattern).
- `CombinedTrailRepository`: provides a unified, separately identified set of both listing types (Composite pattern).
- `TrailCatalog` sorts/filters all records together via Strategy classes.

## User filters

- **Listing type:** Both / Complete hiking routes / GIS trail segments.
- **Difficulty:** All / Easy / Moderate / Hard / Unrated. `Unrated` correctly includes segment records with missing difficulty; `Hard` matches sourced COTREX `Difficult` itineraries.
- **Route shape:** Any / Loop / Out & Back. Only shapes present in the sourced route catalog are shown; a shape filter automatically excludes records without that shape.
- **Sort:** Featured routes first, shortest, longest, least ascent, most ascent, easiest, and name. Unknown measurements sort **last**, not as zero.
- **Search:** By route/segment name, place/region, park or land manager.

Default ordering puts the sourced complete routes first, followed by individual GIS segments. The existing pagination displays 25 listings per page; it preserves active filters on Previous / Next.

## Data accuracy and limitations

These are **source-reported route facts**, not a newly computed hiking-route network. COTREX featured-route pages are public route descriptions; the copied metadata is limited to facts and attribution, not copied articles, routes, photographs, GPX files, descriptions or proprietary geometry. Names, distances, ascent and difficulty may change over time. A route linked here does not mean its trail is currently open or safe. Check the linked COTREX page and land manager before hiking.

The COTREX GIS dataset is a different layer: adding 30,340 *segments* does **not** mean that there are 30,340 complete hiking routes. Do not infer loop/out-and-back, full route distance or ascent from an individual segment.

The route catalog is intentionally limited to **26 initial sourced routes**. There is currently no verified, open-licensed, bulk feed of all COTREX complete routes integrated in this project. To expand, add individually sourced route records to `featured_hiking_routes.json` with distinct `route-cotrex-<id>` IDs, preserving the exact `https://trails.colorado.gov/routes/<id>` source link. Test new data before deploying.

## Commands (from the project directory with `.venv` active)

```bash
python -m unittest discover -s tests -v
python -m trailguide
```

Open port 8000 in Codespaces and try:

- Complete hiking routes → Hard → Out & Back → Most ascent; Mount Garfield should be among the results.
- Complete hiking routes → Easy → Loop; Lily Lake Loop should be available.
- GIS trail segments → Unrated; individual segments should appear with missing facts marked unknown.
- Search `Palisade`; it should find Mount Garfield.
- Click a route's detail and follow the linked official COTREX page.

Deploying to AWS is a separate step after testing. Do not commit the repository's existing `.pem` private key or the patch ZIP. Treat a private key previously committed to Git as compromised; rotate it and remove it from history.
