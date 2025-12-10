# FastAPI Application Template

This is a template for a modern FastAPI application, featuring a clean architecture, asynchronous database access, and a containerized setup.

## Technologies Used

- **Backend:** Python 3.14.2, FastAPI
- **Database:** PostgreSQL
- **ORM & Migrations:** SQLAlchemy, Alembic
- **Data Validation:** Pydantic
- **Package Management:** `uv`
- **Linting & Formatting:** `ruff`
- **Testing:** `pytest`
- **Containerization:** Docker, Docker Compose

## Getting Started

### Prerequisites

- Docker and Docker Compose
- `make`

### Running the Application

1.  **Start the application:**
    ```bash
    make run
    ```
    This command will build the Docker images and start the services. The API will be available at `http://localhost:8000`.

2.  **Apply database migrations:**
    In a separate terminal, run:
    ```bash
    make migrate
    ```

### API Documentation

Once the application is running, you can access the interactive API documentation:

- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Testing

### Running Unit Tests

To run the unit tests, which do not require any external services, use:

```bash
make test_unit
```

### Running Integration Tests

Integration tests run against a real database in an isolated Docker environment. To run them, use:

```bash
make test_integration_docker
```
