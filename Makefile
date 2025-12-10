.PHONY: run migrate migrate-autogenerate format lint check_format unit_tests

run: ## Run the service using Docker
	docker compose up --build

migrate: ## Run database migrations
	docker compose run --build --rm migrations

migrate-autogenerate: ## Autogenerate a new migration file. Use: make migrate-autogenerate m="<message>"
	docker compose run --build --rm \
	  -v $$(pwd)/alembic:/app/alembic \
	  migrations alembic revision --autogenerate -m "$(m)"

format: ## Format the code
	uv run ruff format .

lint: ## Lint the code
	uv run ruff check .

check_format: ## Check code formatting
	uv run ruff format --check .

unit_tests: ## Run unit tests
	uv run pytest app/tests/unit

integration_tests: ## Run integration tests in an isolated Docker environment
	docker compose -p integration-tests down -v || true
	docker compose -p integration-tests run --build --rm server pytest app/tests/integration
	docker compose -p integration-tests down -v

