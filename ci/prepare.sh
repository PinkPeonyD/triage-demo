#!/usr/bin/env bash
# Prepares the test environment: downloads the shared fixtures and checks the services the tests rely on.
set -euo pipefail

echo "== report plugin =="
pip install --retries 1 --timeout 5 --index-url "$PIP_INDEX" pytest-timeout

echo "== shared fixtures =="
curl -fsS --max-time 20 "$FIXTURES_URL" -o fixtures.dat

echo "== secure endpoint =="
curl -fsS --max-time 20 -o /dev/null "$SECURE_URL"

echo "== database image =="
docker pull "$DB_IMAGE"

echo "== warm-up container =="
docker run --rm --memory="$WARMUP_MEM" python:3.12-slim python -c "data = b'x' * (400 * 1024 * 1024); print(len(data))"

echo "== npm registry =="
npm view left-pad version --fetch-retries=0 --registry "$NPM_REGISTRY"

echo "== report storage =="
curl -fsS --max-time 20 -o /dev/null "$REPORT_URL"

echo "== dependency cache =="
curl -fsSL --max-time 30 "$CACHE_URL" -o deps-cache.tgz
tar -tzf deps-cache.tgz > /dev/null

echo "== price service =="
curl -fsS --max-time 20 -o /dev/null "$PRICE_URL"
