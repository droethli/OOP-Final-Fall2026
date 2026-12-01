#!/usr/bin/env bash
# Validate every source before replacing the five presentation images.
set -euo pipefail

diagram_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
render_dir=$(mktemp -d)
trap 'rm -rf -- "$render_dir"' EXIT

if [[ -n ${PLANTUML_JAR:-} ]]; then
    PLANTUML_LIMIT_SIZE=12000 java -Djava.awt.headless=true \
        -jar "$PLANTUML_JAR" -charset UTF-8 -failfast2 -tpng \
        -o "$render_dir" "$diagram_dir"/*.puml
else
    plantuml_image='plantuml/plantuml:1.2026.10@sha256:2cf2f097652701319e29b9e6a809e68d4ddb06fbeeb696705c097da8fa6d0507'
    docker run --rm --user "$(id -u):$(id -g)" \
        -e PLANTUML_LIMIT_SIZE=12000 \
        -v "$diagram_dir:/diagrams:ro" -v "$render_dir:/output" \
        "$plantuml_image" -charset UTF-8 -failfast2 -tpng \
        -o /output '/diagrams/*.puml'
fi

sources=(logical developmental process physical scenarios)
images=('Logical View' 'Developmental View' 'Process View' 'Physical View' 'Scenario View')

for source in "${sources[@]}"; do
    test -s "$render_dir/$source.png"
done

for index in "${!sources[@]}"; do
    cp -- "$render_dir/${sources[$index]}.png" "$diagram_dir/${images[$index]}.png"
    printf 'Updated %s.png\n' "${images[$index]}"
done
