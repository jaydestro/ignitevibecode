#!/bin/bash

# Script to setup and run Azure Cosmos DB emulator (vNext Preview)
# This script sets up the Azure Cosmos DB emulator for local development

echo "=== Azure Cosmos DB Emulator Setup (vNext Preview) ==="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed or not in PATH"
    echo "Please install Docker Desktop from: https://www.docker.com/products/docker-desktop"
    exit 1
fi

echo "✅ Docker is installed"

# Check if Docker is running
if ! docker info &> /dev/null; then
    echo "❌ Docker is not running"
    echo "Please start Docker Desktop and try again"
    exit 1
fi

echo "✅ Docker is running"

# Pull the Azure Cosmos DB emulator image
echo ""
echo "📥 Pulling Azure Cosmos DB emulator image..."
docker pull mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview

if [ $? -ne 0 ]; then
    echo "❌ Failed to pull Docker image"
    exit 1
fi

echo "✅ Docker image pulled successfully"

# Stop any existing container
echo ""
echo "🧹 Stopping any existing Cosmos DB emulator containers..."
docker stop cosmos-emulator 2>/dev/null || true
docker rm cosmos-emulator 2>/dev/null || true

# Run the container
echo ""
echo "🚀 Starting Azure Cosmos DB emulator..."
docker run -d \
    --name cosmos-emulator \
    --publish 8081:8081 \
    --publish 1234:1234 \
    mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview \
    --protocol https

if [ $? -ne 0 ]; then
    echo "❌ Failed to start the emulator"
    exit 1
fi

echo "✅ Azure Cosmos DB emulator started successfully!"
echo ""
echo "📋 Connection Details:"
echo "   Endpoint: https://localhost:8081"
echo "   Primary Key: C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw/Jw=="
echo "   Data Explorer: http://localhost:1234"
echo ""
echo "⏰ The emulator may take a few seconds to fully initialize..."
echo ""
echo "🎯 You can now run your Flask app with: python app.py"
echo ""
echo "To stop the emulator, run: docker stop cosmos-emulator"
echo "To start it again, run: docker start cosmos-emulator"
echo ""

# Wait for the emulator to be ready
echo "⏳ Waiting for emulator to be ready..."
for i in {1..30}; do
    if curl -k -s https://localhost:8081/ > /dev/null 2>&1; then
        echo "✅ Emulator is ready!"
        break
    fi
    echo "   Attempt $i/30 - Waiting..."
    sleep 2
done

echo ""
echo "🎉 Setup complete! Your Azure Cosmos DB emulator is running."
