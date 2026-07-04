# Base image pinned by digest for reproducibility (python:3.13-slim, multi-arch index).
FROM python@sha256:eb43ff125d8d58d7449dcba7d336c23bcac412f526d861db493b9994d8010280

# Test dependencies for the verifier (kept out of the agent's way; used by tests/test.sh).
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is copied into the agent environment. No solution is leaked.
COPY access.log /app/access.log
