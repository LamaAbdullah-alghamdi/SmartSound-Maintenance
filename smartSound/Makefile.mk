# Makefile
.PHONY: install test run build deploy clean

# Variables
PYTHON = python3
PIP = pip3
PROJECT_NAME = smartsound-maintenance
DOCKER_IMAGE = smartsound/maintenance

# Installation
install:
	$(PIP) install -r requirements.txt

install-dev:
	$(PIP) install -r requirements.txt
	$(PIP) install pytest pytest-cov pytest-mock black flake8

# Testing
test:
	pytest tests/ -v --cov=src

test-cov:
	pytest tests/ -v --cov=src --cov-report=html

lint:
	black src/ tests/
	flake8 src/ tests/ --max-line-length=88

# Running
run:
	uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000

run-production:
	uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --workers 4

# Docker
build:
	docker build -t $(DOCKER_IMAGE):latest .

run-docker:
	docker run -p 8000:8000 $(DOCKER_IMAGE):latest

# Data processing
process-data:
	$(PYTHON) scripts/process_audio_data.py

train-models:
	$(PYTHON) scripts/train_models.py

# Deployment
deploy-staging:
	$(PYTHON) scripts/deploy.py --env staging

deploy-production:
	$(PYTHON) scripts/deploy.py --env production

# Cleaning
clean:
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -delete
	rm -rf .coverage htmlcov build dist

clean-data:
	rm -rf data/processed/*
	rm -rf data/models/*

# Help
help:
	@echo "Available commands:"
	@echo "  install      - Install dependencies"
	@echo "  test         - Run tests"
	@echo "  run          - Start development server"
	@echo "  build        - Build Docker image"
	@echo "  train-models - Train AI models"
	@echo "  deploy-*     - Deploy to different environments"
	@echo "  clean        - Clean temporary files"