FROM python:3.14.2-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install uv (fast package manager)
RUN pip install --no-cache-dir uv

# Copy dependency definitions and install into a project-local venv (.venv/)
COPY pyproject.toml uv.lock* ./
RUN uv sync --frozen --no-cache

# Add app code
COPY app app

# Create non-root user and give it ownership
RUN groupadd --system app && useradd --system --create-home --gid app app \
 && chown -R app:app /app
USER app

# Use the venv created by uv
ENV PATH="/app/.venv/bin:${PATH}"

EXPOSE 8000

# Run via FastAPI CLI (uses uvicorn under the hood)
CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]
