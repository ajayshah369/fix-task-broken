# Pinned by digest for a reproducible build.
# Tag shown for readability: python:3.12-slim-bookworm
FROM python:3.12-slim-bookworm@sha256:a5d9a95a366e9cb09c32e2623ae98320433f169b2974b451969459ca585e009a

# Verifier dependencies are baked in so the verifier runs without network access.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Copy in ONLY the task input. The reference solution is never shipped into the
# agent image (the old solution_hint.py leak has been removed).
COPY access.log /app/access.log
