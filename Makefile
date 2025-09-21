.PHONY: help install dev build test clean docker-build docker-up docker-down

# Default target
help:
	@echo "Available commands:"
	@echo "  install      - Install all dependencies"
	@echo "  dev          - Start development servers"
	@echo "  build        - Build production assets"
	@echo "  test         - Run all tests"
	@echo "  clean        - Clean build artifacts"
	@echo "  docker-build - Build Docker images"
	@echo "  docker-up    - Start Docker services"
	@echo "  docker-down  - Stop Docker services"
	@echo "  setup        - Initial project setup"

# Install dependencies
install:
	@echo "Installing backend dependencies..."
	cd backend && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && pnpm install

# Start development servers
dev:
	@echo "Starting development servers..."
	@echo "Backend will be available at http://localhost:8000"
	@echo "Frontend will be available at http://localhost:5173"
	@echo "Press Ctrl+C to stop all servers"
	@make -j2 dev-backend dev-frontend

dev-backend:
	cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	cd frontend && pnpm run dev --host

# Build production assets
build:
	@echo "Building production assets..."
	cd frontend && pnpm run build
	@echo "Build complete!"

# Run tests
test:
	@echo "Running backend tests..."
	cd backend && python -m pytest tests/ -v
	@echo "Running frontend tests..."
	cd frontend && pnpm test

# Clean build artifacts
clean:
	@echo "Cleaning build artifacts..."
	rm -rf backend/__pycache__
	rm -rf backend/**/__pycache__
	rm -rf frontend/dist
	rm -rf frontend/node_modules/.cache
	@echo "Clean complete!"

# Docker commands
docker-build:
	@echo "Building Docker images..."
	docker-compose build

docker-up:
	@echo "Starting Docker services..."
	docker-compose up -d
	@echo "Services started!"
	@echo "Frontend: http://localhost:3000"
	@echo "Backend: http://localhost:8000"
	@echo "API Docs: http://localhost:8000/docs"

docker-down:
	@echo "Stopping Docker services..."
	docker-compose down

docker-logs:
	docker-compose logs -f

# Initial project setup
setup:
	@echo "Setting up AI Campus Admin Agent..."
	@if [ ! -f .env ]; then cp .env.example .env; echo "Created .env file"; fi
	@if [ ! -f frontend/.env ]; then cp frontend/.env.example frontend/.env; echo "Created frontend/.env file"; fi
	@echo "Please edit .env files with your configuration"
	@echo "Setup complete! Run 'make install' to install dependencies"

# Database commands
db-init:
	@echo "Initializing database..."
	docker-compose exec mongodb mongo campus_admin /docker-entrypoint-initdb.d/init-mongo.js

db-reset:
	@echo "Resetting database..."
	docker-compose exec mongodb mongo campus_admin --eval "db.dropDatabase()"
	@make db-init

# Linting and formatting
lint:
	@echo "Running linters..."
	cd backend && python -m flake8 .
	cd frontend && pnpm run lint

format:
	@echo "Formatting code..."
	cd backend && python -m black .
	cd frontend && pnpm run format

# Security checks
security:
	@echo "Running security checks..."
	cd backend && python -m bandit -r .
	cd frontend && pnpm audit

# Production deployment
deploy-prod:
	@echo "Deploying to production..."
	docker-compose -f docker-compose.prod.yml up -d --build
	@echo "Production deployment complete!"

