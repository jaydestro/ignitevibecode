@echo off
REM Script to setup and run Azure Cosmos DB emulator (vNext Preview)
REM This script sets up the Azure Cosmos DB emulator for local development

echo === Azure Cosmos DB Emulator Setup (vNext Preview) ===
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed or not in PATH
    echo Please install Docker Desktop from: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo ✅ Docker is installed

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not running
    echo Please start Docker Desktop and try again
    pause
    exit /b 1
)

echo ✅ Docker is running

REM Pull the Azure Cosmos DB emulator image
echo.
echo 📥 Pulling Azure Cosmos DB emulator image...
docker pull mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview

if %errorlevel% neq 0 (
    echo ❌ Failed to pull Docker image
    pause
    exit /b 1
)

echo ✅ Docker image pulled successfully

REM Stop any existing container
echo.
echo 🧹 Stopping any existing Cosmos DB emulator containers...
docker stop cosmos-emulator >nul 2>&1
docker rm cosmos-emulator >nul 2>&1

REM Run the container
echo.
echo 🚀 Starting Azure Cosmos DB emulator...
docker run -d --name cosmos-emulator --publish 8081:8081 --publish 1234:1234 mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview --protocol https

if %errorlevel% neq 0 (
    echo ❌ Failed to start the emulator
    pause
    exit /b 1
)

echo ✅ Azure Cosmos DB emulator started successfully!
echo.
echo 📋 Connection Details:
echo    Endpoint: https://localhost:8081
echo    Primary Key: C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw/Jw==
echo    Data Explorer: http://localhost:1234
echo.
echo ⏰ The emulator may take a few seconds to fully initialize...
echo.
echo 🎯 You can now run your Flask app with: python app.py
echo.
echo To stop the emulator, run: docker stop cosmos-emulator
echo To start it again, run: docker start cosmos-emulator
echo.

REM Wait for the emulator to be ready
echo ⏳ Waiting for emulator to be ready...
timeout /t 10 /nobreak >nul

echo.
echo 🎉 Setup complete! Your Azure Cosmos DB emulator is running.
echo.
pause
