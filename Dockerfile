# Use a slim Python image for a smaller final image size.
FROM python:3.13-slim as base

# Install uv, a fast Python package installer.
RUN pip install uv

# Set the working directory in the container.
WORKDIR /app


# --- Builder Stage ---
# This stage installs dependencies.
FROM base as builder

# Copy dependency definitions.
COPY pyproject.toml uv.lock* ./

# Install dependencies using uv.
# Leverage a cache mount to speed up subsequent builds in CI.
RUN --mount=type=cache,target=/root/.cache/uv uv pip sync

# --- Final Stage ---
# This stage creates the final, smaller image.
FROM base

# Copy the installed dependencies from the builder stage.
COPY --from=builder /app/.venv ./.venv

# Set the PATH to include the virtual environment's bin directory.
ENV PATH="/app/.venv/bin:$PATH"

# Copy the application source code.
COPY ./app ./app

# Expose the port the app runs on.
EXPOSE 8000
