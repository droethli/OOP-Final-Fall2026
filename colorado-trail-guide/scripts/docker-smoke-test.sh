
#!/usr/bin/env bash

# Verify that the application starts and responds over HTTP.

set -euo pipefail

if [ "$#" -eq 0 ]; then
    set -- colorado-trail-guide:production
fi

echo "Starting Docker container..."

CONTAINER=$(docker run -d -p 127.0.0.1::8000 "$@")

cleanup() {
    docker rm -f "$CONTAINER" > /dev/null
}

trap cleanup EXIT

ADDRESS=$(docker port "$CONTAINER" 8000/tcp)
BASE_URL="http://${ADDRESS}"

echo "Application URL: $BASE_URL"

echo "Checking health endpoint..."

if ! HEALTH=$(curl -fsS \
    --retry 20 \
    --retry-all-errors \
    --retry-connrefused \
    --retry-delay 1 \
    --max-time 5 \
    "$BASE_URL/health"); then
    docker logs "$CONTAINER"
    exit 1
fi

echo "$HEALTH"

echo "$HEALTH" | python3 -c \
    'import json, sys; assert json.load(sys.stdin)["status"] == "ok"'

echo "Checking homepage..."

curl -fsS "$BASE_URL/" > /dev/null

echo "Checking trail search..."

curl -fsS "$BASE_URL/?q=grand+junction" > /dev/null

echo "Docker smoke tests passed successfully."
