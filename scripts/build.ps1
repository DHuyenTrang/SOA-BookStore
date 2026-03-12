# Build script with optimization for Book Store Microservices
# Enables BuildKit for faster, more efficient builds

Write-Host "🚀 Building Book Store Microservices with optimizations..." -ForegroundColor Cyan

# Enable Docker BuildKit for faster builds
$env:DOCKER_BUILDKIT = "1"
$env:COMPOSE_DOCKER_CLI_BUILD = "1"

# Build with progress output
Write-Host "`n📦 Building all services..." -ForegroundColor Yellow
docker compose build --parallel

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ Build completed successfully!" -ForegroundColor Green
    Write-Host "`n🎯 To start services, run:" -ForegroundColor Cyan
    Write-Host "   docker compose up" -ForegroundColor White
    Write-Host "`nOr to build and start in one command:" -ForegroundColor Cyan
    Write-Host "   docker compose up --build" -ForegroundColor White
} else {
    Write-Host "`n❌ Build failed!" -ForegroundColor Red
    exit 1
}
