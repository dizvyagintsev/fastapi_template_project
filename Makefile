.PHONY: run migrate migrate-autogenerate

run: ## Run the service using Docker
	docker compose up --build

migrate: ## Run database migrations
	docker compose run --build --rm migrations

migrate-autogenerate: ## Autogenerate a new migration file. Use: make migrate-autogenerate m="<message>"
	docker compose run --build --rm \
	  -v $$(pwd)/alembic:/app/alembic \
	  migrations alembic revision --autogenerate -m "$(m)"
