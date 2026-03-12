#!/bin/bash
# Build script with optimization for Book Store Microservices
# Enables BuildKit for faster, more efficient builds

echo "🚀 Building Book Store Microservices with optimizations..."

# Enable Docker BuildKit for faster builds
export DOCKER_BUILDKIT=1
export COMPOSE_DOCKER_CLI_BUILD=1

# Build with progress output
echo ""
echo "📦 Building all services..."
docker compose build --parallel

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Build completed successfully!"
    echo ""
    echo "🎯 To start services, run:"
    echo "   docker compose up"
    echo ""
    echo "Or to build and start in one command:"
    echo "   docker compose up --build"
else
    echo ""
    echo "❌ Build failed!"
    exit 1
fi
