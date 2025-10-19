#!/bin/bash
# HexStrike AI MCP Server Deployment Script
# Production-ready deployment for Gemini API integration

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Configuration
PROJECT_NAME="hexstrike-mcp-server"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}HexStrike AI MCP Server Deployment${NC}"
echo -e "${GREEN}========================================${NC}"

# Function to print status messages
print_status() {
    echo -e "${YELLOW}[*]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

# Check if running as root (not recommended)
if [ "$EUID" -eq 0 ]; then
    print_error "Please do not run this script as root"
    exit 1
fi

# Check prerequisites
print_status "Checking prerequisites..."

# Check Python version
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
MIN_VERSION="3.8"

if [ "$(printf '%s\n' "$MIN_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$MIN_VERSION" ]; then
    print_error "Python 3.8+ required (found $PYTHON_VERSION)"
    exit 1
fi

print_success "Python $PYTHON_VERSION found"

# Check Docker (optional)
if command -v docker &> /dev/null; then
    print_success "Docker found"
    DOCKER_AVAILABLE=true
else
    print_status "Docker not found (optional for containerized deployment)"
    DOCKER_AVAILABLE=false
fi

# Check environment file
if [ ! -f "$SCRIPT_DIR/.env" ]; then
    print_status "Creating .env file from template..."
    cp "$SCRIPT_DIR/.env.example" "$SCRIPT_DIR/.env"
    print_status "Please edit .env file with your Gemini API key"
    print_status "Get your API key from: https://makersuite.google.com/app/apikey"
    read -p "Press enter when ready to continue..."
fi

# Load environment variables
source "$SCRIPT_DIR/.env"

# Validate Gemini API key
if [ -z "$GEMINI_API_KEY" ] || [ "$GEMINI_API_KEY" = "your_gemini_api_key_here" ]; then
    print_error "Please set GEMINI_API_KEY in .env file"
    exit 1
fi

print_success "Environment variables loaded"

# Deployment mode selection
echo ""
echo "Select deployment mode:"
echo "1) Local (Python virtual environment)"
echo "2) Docker (containerized)"
read -p "Enter choice [1-2]: " deploy_choice

case $deploy_choice in
    1)
        print_status "Deploying in local mode..."

        # Create virtual environment
        if [ ! -d "$SCRIPT_DIR/venv" ]; then
            print_status "Creating virtual environment..."
            python3 -m venv "$SCRIPT_DIR/venv"
            print_success "Virtual environment created"
        fi

        # Activate virtual environment
        source "$SCRIPT_DIR/venv/bin/activate"

        # Upgrade pip
        print_status "Upgrading pip..."
        pip install --upgrade pip > /dev/null 2>&1

        # Install requirements
        print_status "Installing Python dependencies..."
        pip install -r "$SCRIPT_DIR/requirements.txt"
        print_success "Dependencies installed"

        # Create necessary directories
        mkdir -p "$SCRIPT_DIR/logs"
        mkdir -p "$SCRIPT_DIR/cache"
        mkdir -p "$SCRIPT_DIR/output"

        print_success "Directories created"

        # Run server
        print_status "Starting MCP Server..."
        python3 "$SCRIPT_DIR/server.py"
        ;;

    2)
        if [ "$DOCKER_AVAILABLE" = false ]; then
            print_error "Docker is not installed"
            exit 1
        fi

        print_status "Deploying with Docker..."

        # Build Docker image
        print_status "Building Docker image..."
        docker-compose -f "$SCRIPT_DIR/docker-compose.yml" build
        print_success "Docker image built"

        # Start services
        print_status "Starting Docker containers..."
        docker-compose -f "$SCRIPT_DIR/docker-compose.yml" up -d
        print_success "Containers started"

        # Show logs
        print_status "Showing logs (Ctrl+C to exit)..."
        docker-compose -f "$SCRIPT_DIR/docker-compose.yml" logs -f mcp-server
        ;;

    *)
        print_error "Invalid choice"
        exit 1
        ;;
esac

print_success "Deployment complete!"
