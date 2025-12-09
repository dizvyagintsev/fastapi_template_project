.PHONY: run migrate migrate-autogenerate

run: ## Run the service using Docker
	docker compose up --build

migrate: ## Run database migrations
	docker compose run --rm app alembic upgrade head

migrate-autogenerate: ## Autogenerate a new migration file. Use: make migrate-autogenerate m="<message>"
	docker compose run --rm app alembic revision --autogenerate -m "$(m)"
