# HexStrike AI MCP Server - Quick Start Guide

Get up and running with the HexStrike AI MCP Server in 5 minutes.

## Prerequisites

- Python 3.8 or higher
- Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## Installation Steps

### 1. Navigate to MCP Server Directory

```bash
cd /home/MrFkry/Agent/mcp_server
```

### 2. Setup Environment Variables

```bash
# Copy environment template
cp .env.example .env

# Edit and add your Gemini API key
nano .env  # or use your preferred editor
```

Update this line:
```bash
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

### 3. Run Deployment Script

```bash
chmod +x deploy.sh
./deploy.sh
```

Choose option `1` for local deployment (easiest for first-time setup).

### 4. Verify Installation

You should see output like:

```
========================================
HexStrike AI MCP Server Starting
========================================
Server: hexstrike-ai
BOAZ Available: True
Tools Database: /home/MrFkry/Agent/tools
========================================
MCP Server running on stdio
```

## Usage Examples

### Example 1: Generate Evasive Payload

The MCP server communicates via stdio using the Model Context Protocol. You can integrate it with any MCP-compatible client.

**Tool Call:**
```json
{
  "name": "boaz_generate_payload",
  "arguments": {
    "input_file": "/path/to/payload.exe",
    "output_file": "/tmp/evasive_payload.exe",
    "loader": 77,
    "encoding": "aes",
    "compiler": "akira",
    "obfuscate": true,
    "anti_emulation": true
  }
}
```

### Example 2: Search Security Tools

**Tool Call:**
```json
{
  "name": "tools_search",
  "arguments": {
    "query": "cloud security",
    "region": "USA",
    "year": "2024",
    "limit": 5
  }
}
```

### Example 3: Using with Gemini Client

```python
import asyncio
from gemini_client import GeminiMCPClient, GeminiConfig, InteractiveMCPSession

async def main():
    # Initialize Gemini client
    config = GeminiConfig(api_key="your_api_key")
    client = GeminiMCPClient(config)

    # MCP tools (would come from MCP server)
    mcp_tools = [
        {
            "name": "boaz_generate_payload",
            "description": "Generate evasive payload",
            "inputSchema": {}
        }
    ]

    # Create session
    session = InteractiveMCPSession(client, mcp_tools)

    # Process user input
    response = await session.process_user_input(
        "Generate an evasive payload for Windows 11 with maximum stealth"
    )

    print(response)

asyncio.run(main())
```

## Docker Quick Start

If you prefer Docker:

```bash
# Make sure Docker is installed
docker --version

# Run deployment script and choose option 2
./deploy.sh
# Select: 2) Docker (containerized)

# Or manually:
docker-compose up -d

# View logs
docker-compose logs -f mcp-server
```

## Testing the Server

### Check Server Health

```python
# Use the system_health tool
{
  "name": "system_health",
  "arguments": {}
}
```

Expected response:
```json
{
  "status": "healthy",
  "uptime_seconds": 123.45,
  "total_requests": 0,
  "boaz_available": true,
  "tools_database_available": true
}
```

### List Available Loaders

```python
{
  "name": "boaz_list_loaders",
  "arguments": {
    "category": "all"
  }
}
```

### List Available Encoders

```python
{
  "name": "boaz_list_encoders",
  "arguments": {}
}
```

## Common Commands

```bash
# View logs
tail -f server.log

# Stop server (if running in background)
pkill -f "python3 server.py"

# Restart server
./deploy.sh

# Check Python environment
source venv/bin/activate
pip list | grep mcp

# Update dependencies
pip install -r requirements.txt --upgrade
```

## Troubleshooting

### "GEMINI_API_KEY not set"

Make sure you've edited `.env` file and added your actual API key:

```bash
nano .env
# Set: GEMINI_API_KEY=your_actual_key_here
```

### "BOAZ framework is not available"

Verify BOAZ_beta exists:

```bash
ls -la /home/MrFkry/Agent/BOAZ_beta
```

If not found, update `.env`:

```bash
BOAZ_PATH=/path/to/your/BOAZ_beta
```

### "Module not found"

Reinstall dependencies:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Next Steps

1. **Read Full Documentation**: See [README.md](README.md) for complete guide
2. **Explore Tools**: Check out all 9 available MCP tools
3. **Configure**: Customize `config.yaml` for your needs
4. **Monitor**: Set up Prometheus and Grafana for metrics
5. **Deploy**: Use Docker Compose for production deployment

## Getting Help

- **Documentation**: See [README.md](README.md)
- **Configuration**: See [config.yaml](config.yaml)
- **Issues**: Report bugs on GitHub
- **Community**: Join discussions

## Security Notice

⚠️ This tool is for authorized security testing only. Ensure you have proper authorization before using any security tools or techniques.

---

**Ready to go?** Start making requests to the MCP server!

For more advanced usage, see the full [README.md](README.md).
