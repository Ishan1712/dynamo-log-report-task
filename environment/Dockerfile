# Base image pinned by digest for a reproducible agent/verifier environment.
# python:3.12-slim-bookworm
FROM python@sha256:8a7e7cc04fd3e2bd787f7f24e22d5d119aa590d429b50c95dfe12b3abe52f48b

# pytest (and the CTRF reporter) are baked into the single task image so the
# verifier installs nothing at test time.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task seed data. The solution and tests are NEVER baked into the image.
COPY access.log /app/access.log
