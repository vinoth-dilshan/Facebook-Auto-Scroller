Write-Host "Facebook Auto Scroller" -ForegroundColor Cyan

# Build Docker image
docker build -t fb-scroller -f docker/Dockerfile .

# Run it
docker run --rm fb-scroller