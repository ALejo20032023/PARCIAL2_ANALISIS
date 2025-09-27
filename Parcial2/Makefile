.PHONY: help install run test clean docker-build docker-up docker-down migrate

# Variables
PYTHON = python
PIP = pip
DOCKER = docker
DOCKER_COMPOSE = docker-compose

# Ayuda
help:
	@echo "Comandos disponibles:"
	@echo "  install      - Instalar dependencias"
	@echo "  run          - Ejecutar la aplicación localmente"
	@echo "  test         - Ejecutar tests"
	@echo "  clean        - Limpiar archivos temporales"
	@echo "  docker-build - Construir imagen Docker"
	@echo "  docker-up    - Levantar servicios con Docker Compose"
	@echo "  docker-down  - Detener servicios de Docker Compose"
	@echo "  migrate      - Ejecutar migraciones de Alembic"

# Instalar dependencias
install:
	$(PIP) install -r requirements.txt

# Ejecutar la aplicación localmente
run:
	$(PYTHON) -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Ejecutar tests
test:
	$(PYTHON) -m pytest tests/ -v

# Limpiar archivos temporales
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf .coverage

# Construir imagen Docker
docker-build:
	$(DOCKER) build -t panaderia-api .

# Levantar servicios con Docker Compose
docker-up:
	$(DOCKER_COMPOSE) up --build

# Detener servicios de Docker Compose
docker-down:
	$(DOCKER_COMPOSE) down

# Ejecutar migraciones de Alembic
migrate:
	alembic upgrade head

# Crear migración
migrate-create:
	alembic revision --autogenerate -m "Initial migration"

# Ver estado de migraciones
migrate-status:
	alembic current

# Revertir migración
migrate-downgrade:
	alembic downgrade -1
