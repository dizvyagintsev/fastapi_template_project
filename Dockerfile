FROM python:3.14.2-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock* ./
RUN uv sync --frozen --no-cache --no-dev

COPY app app
COPY alembic alembic
COPY alembic.ini .

RUN groupadd --system app && useradd --system --create-home --gid app app \
 && chown -R app:app /app
USER app

ENV PATH="/app/.venv/bin:${PATH}"

EXPOSE 8000

CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]
