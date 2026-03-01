.PHONY: help install lint test run docker clean

help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-12s\033[0m %s\n", $$1, $$2}'

install: ## Instala deps
	pip install -r requirements.txt

lint: ## Linters
	ruff check src/ tests/

test: ## Testes + cobertura
	pytest tests/ -v --cov=src/orion --cov-report=term-missing

run: ## Inicia ORION
	uvicorn src.orion.api.app:create_app --factory --reload --host 0.0.0.0 --port 8000

docker: ## Docker up
	docker compose up --build -d

clean: ## Limpa cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache htmlcov
