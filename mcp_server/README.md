# HexStrike AI MCP Server - Production Ready

**Model Context Protocol Server with Gemini API Integration**

A production-ready MCP (Model Context Protocol) server that integrates Google's Gemini API with the HexStrike AI cybersecurity platform, providing access to:

- 🛡️ **BOAZ Evasion Framework**: 77+ loaders, 12+ encoding schemes, LLVM obfuscation
- 🔧 **Security Tools Database**: 1,725+ curated tools from Black Hat Arsenal (2013-2025)
- 🎯 **Strategic Task Generation**: AI-powered planning for security engagements
- 📊 **Advanced Analytics**: Binary analysis, entropy calculation, tool orchestration

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [API Reference](#api-reference)
- [Deployment](#deployment)
- [Monitoring](#monitoring)
- [Security](#security)
- [Troubleshooting](#troubleshooting)

## Features

### Core Capabilities

✅ **Gemini API Integration**
- Production-ready Google Gemini API client
- Advanced conversation management
- Tool-aware prompting and response processing
- Streaming support for long-running operations

✅ **BOAZ Framework Integration**
- Full access to 77+ process injection loaders
- 12+ encoding schemes (UUID, XOR, AES, ChaCha20, etc.)
- LLVM-based obfuscation (Pluto and Akira compilers)
- Entropy analysis and reduction
- Multi-layered evasion strategies

✅ **Security Tools Database**
- Search across 1,725+ tools
- Filter by region, year, category
- Comprehensive metadata (GitHub URLs, descriptions, authors)
- Regional coverage: USA, Europe, Asia, Canada, MEA
- Time span: 2013-2025

✅ **Production Features**
- Rate limiting (token bucket algorithm)
- Error handling and recovery
- Structured logging with request tracing
- Prometheus metrics integration
- Health checks and monitoring
- Input validation and sanitization
- Caching layer for performance
- Request timeout management

✅ **Deployment Options**
- Local deployment with Python virtual environment
- Docker containerization
- Docker Compose orchestration with Redis, Prometheus, Grafana
- Kubernetes-ready configuration

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     HexStrike AI MCP Server                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────┐     ┌─────────────────┐                   │
│  │  Gemini Client  │────▶│   MCP Server    │                   │
│  │  (API Wrapper)  │     │  (Tool Router)  │                   │
│  └─────────────────┘     └─────────────────┘                   │
│           │                       │                             │
│           │                       ▼                             │
│           │         ┌─────────────────────────────┐             │
│           │         │    Middleware Layer         │             │
│           │         ├─────────────────────────────┤             │
│           │         │ • Rate Limiting             │             │
│           │         │ • Error Handling            │             │
│           │         │ • Logging & Metrics         │             │
│           │         │ • Input Validation          │             │
│           │         │ • Caching                   │             │
│           │         └─────────────────────────────┘             │
│           │                       │                             │
│           └───────────┬───────────┘                             │
│                       ▼                                         │
│         ┌─────────────────────────────────┐                     │
│         │         Tool Handlers           │                     │
│         ├─────────────────────────────────┤                     │
│         │ • BOAZ Manager                  │                     │
│         │ • Tools Search Engine           │                     │
│         │ • Binary Analyzer               │                     │
│         │ • Strategic Task Generator      │                     │
│         │ • System Health Monitor         │                     │
│         └─────────────────────────────────┘                     │
│                       │                                         │
│                       ▼                                         │
│         ┌─────────────────────────────────┐                     │
│         │      Data & Resources           │                     │
│         ├─────────────────────────────────┤                     │
│         │ • BOAZ Framework (77+ loaders)  │                     │
│         │ • Tools Database (1,725+ tools) │                     │
│         │ • Configuration Files           │                     │
│         └─────────────────────────────────┘                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Prerequisites

### System Requirements

- **Operating System**: Linux (Ubuntu 20.04+ recommended), macOS, or Windows (WSL2)
- **Python**: 3.8 or higher
- **RAM**: Minimum 4GB (8GB+ recommended for BOAZ operations)
- **Disk**: 10GB+ free space
- **Network**: Internet access for Gemini API

### Software Dependencies

```bash
# Python 3.8+
python3 --version

# Git
git --version

# Docker (optional, for containerized deployment)
docker --version
docker-compose --version
```

### API Keys

- **Gemini API Key**: Get yours at [Google AI Studio](https://makersuite.google.com/app/apikey)

## Quick Start

### 1. Clone the Repository

```bash
cd /home/MrFkry/Agent/mcp_server
```

### 2. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your Gemini API key
nano .env
```

Update the following line:
```bash
GEMINI_API_KEY=your_actual_api_key_here
```

### 3. Deploy

**Option A: Automated Deployment (Recommended)**

```bash
./deploy.sh
```

Follow the prompts to choose between local or Docker deployment.

**Option B: Manual Local Deployment**

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
python3 server.py
```

**Option C: Docker Deployment**

```bash
# Build and start containers
docker-compose up -d

# View logs
docker-compose logs -f mcp-server

# Stop containers
docker-compose down
```

### 4. Verify Installation

The server will start on stdio and communicate via the MCP protocol. You should see:

```
2025-10-19 12:00:00 - hexstrike-mcp - INFO - HexStrike AI MCP Server Starting
2025-10-19 12:00:00 - hexstrike-mcp - INFO - BOAZ Available: True
2025-10-19 12:00:00 - hexstrike-mcp - INFO - MCP Server running on stdio
```

## Configuration

### Configuration File: `config.yaml`

```yaml
server:
  name: "hexstrike-ai-mcp"
  log_level: "INFO"

gemini:
  model: "gemini-pro"
  temperature: 0.7
  max_output_tokens: 8192

security:
  enable_rate_limiting: true
  rate_limit_requests_per_minute: 60
  max_concurrent_requests: 10

performance:
  worker_threads: 4
  enable_caching: true
  cache_size_mb: 500
```

### Environment Variables

See `.env.example` for all available environment variables.

Key variables:
- `GEMINI_API_KEY`: Your Gemini API key **(required)**
- `BOAZ_PATH`: Path to BOAZ framework
- `TOOLS_DB_PATH`: Path to tools database
- `ENABLE_RATE_LIMITING`: Enable/disable rate limiting
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR)

## API Reference

### Available Tools

#### 1. `boaz_generate_payload`

Generate evasive payload using BOAZ framework.

**Parameters:**
```json
{
  "input_file": "/path/to/payload.exe",
  "output_file": "/path/to/output.exe",
  "loader": 77,
  "encoding": "aes",
  "compiler": "akira",
  "obfuscate": true,
  "anti_emulation": true,
  "etw": true
}
```

**Response:**
```json
{
  "status": "success",
  "output_file": "/path/to/output.exe",
  "entropy_score": 6.2,
  "file_size": 524288,
  "generation_time": 45.3
}
```

#### 2. `boaz_list_loaders`

List available BOAZ loaders.

**Parameters:**
```json
{
  "category": "threadless"  // Options: syscall, stealth, memory_guard, threadless, all
}
```

#### 3. `tools_search`

Search the security tools database.

**Parameters:**
```json
{
  "query": "cloud security",
  "region": "USA",
  "year": "2024",
  "category": "Red Teaming",
  "limit": 10
}
```

#### 4. `boaz_analyze_binary`

Analyze binary file for entropy and signatures.

**Parameters:**
```json
{
  "file_path": "/path/to/binary.exe"
}
```

#### 5. `strategic_task_generate`

Generate strategic task plan for security engagement.

**Parameters:**
```json
{
  "strategy": "maximum_stealth",
  "target_info": {
    "os": "Windows 11",
    "av_edr": "Windows Defender + Sophos EDR"
  }
}
```

### Using with Gemini Client

```python
from gemini_client import GeminiMCPClient, GeminiConfig

# Initialize client
config = GeminiConfig(api_key="your_api_key")
client = GeminiMCPClient(config)

# Start chat session
client.start_chat(system_prompt="You are HexStrike AI assistant")

# Send request
response = await client.send_message(
    "Generate an evasive payload for Windows 11 with maximum stealth"
)

print(response)
```

## Deployment

### Local Deployment

Best for development and testing.

```bash
# Activate virtual environment
source venv/bin/activate

# Run server
python3 server.py

# Run in background with logs
nohup python3 server.py > server.log 2>&1 &
```

### Docker Deployment

Best for production environments.

```bash
# Build image
docker build -t hexstrike-mcp:latest .

# Run container
docker run -d \
  --name hexstrike-mcp \
  -p 8080:8080 \
  -p 9090:9090 \
  --env-file .env \
  -v $(pwd)/logs:/app/logs \
  hexstrike-mcp:latest
```

### Docker Compose Deployment

Includes Redis, Prometheus, and Grafana.

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Restart specific service
docker-compose restart mcp-server
```

### Kubernetes Deployment

See `k8s/` directory for Kubernetes manifests.

```bash
# Apply configurations
kubectl apply -f k8s/

# Check status
kubectl get pods -n hexstrike

# View logs
kubectl logs -f deployment/mcp-server -n hexstrike
```

## Monitoring

### Health Checks

**HTTP Endpoint:** `http://localhost:9090/health`

```bash
curl http://localhost:9090/health
```

Response:
```json
{
  "status": "healthy",
  "uptime_seconds": 3600,
  "total_requests": 150,
  "boaz_available": true
}
```

### Metrics

**Prometheus Metrics:** `http://localhost:9090/metrics`

Key metrics:
- `hexstrike_requests_total`: Total number of requests
- `hexstrike_request_duration_seconds`: Request duration histogram
- `hexstrike_tool_usage_total`: Tool usage counter by tool name
- `hexstrike_errors_total`: Error counter by error type
- `hexstrike_cache_hits_total`: Cache hit counter
- `hexstrike_cache_misses_total`: Cache miss counter

### Grafana Dashboards

Access Grafana at `http://localhost:3000`

Default credentials:
- Username: `admin`
- Password: `admin`

Pre-configured dashboards:
- **System Overview**: CPU, memory, disk usage
- **Request Analytics**: Request rate, response time, error rate
- **Tool Usage**: Most used tools, execution time distribution
- **Cache Performance**: Hit rate, size, eviction rate

### Logs

Logs are written to:
- **Console**: stdout (INFO level)
- **File**: `/home/MrFkry/Agent/mcp_server/server.log` (all levels)

Log format:
```
2025-10-19 12:00:00 - hexstrike-mcp - INFO - Tool call: boaz_generate_payload | Request #42
```

View logs:
```bash
# Tail logs
tail -f server.log

# Search logs
grep "ERROR" server.log

# View with timestamps
less +F server.log
```

## Security

### Best Practices

1. **API Key Protection**
   - Never commit `.env` file to version control
   - Use environment variables or secrets management
   - Rotate API keys regularly

2. **Rate Limiting**
   - Enabled by default (60 requests/minute)
   - Adjust in `config.yaml` based on your needs
   - Monitor rate limit violations

3. **Input Validation**
   - All inputs are validated and sanitized
   - Blocked patterns: `../`, `~`, `/etc`, `/root`
   - Maximum input length: 10,000 characters

4. **Network Security**
   - Run behind reverse proxy (nginx, Apache)
   - Enable HTTPS/TLS
   - Use firewall rules

5. **File Permissions**
   - Server runs as non-root user
   - Restricted file system access
   - Read-only mounts for BOAZ and tools database

### Security Checklist

- [ ] Gemini API key stored securely
- [ ] Rate limiting enabled
- [ ] Input validation configured
- [ ] Logs are monitored
- [ ] Firewall rules in place
- [ ] Regular security updates
- [ ] Backup and recovery plan

## Troubleshooting

### Common Issues

#### 1. "BOAZ framework is not available"

**Cause**: BOAZ_beta directory not found or not accessible.

**Solution**:
```bash
# Check BOAZ path
ls -la /home/MrFkry/Agent/BOAZ_beta

# Update .env file
BOAZ_PATH=/path/to/BOAZ_beta
```

#### 2. "Gemini API key not set"

**Cause**: API key missing or invalid in `.env`.

**Solution**:
```bash
# Edit .env
nano .env

# Set key
GEMINI_API_KEY=your_actual_key_here
```

#### 3. "Rate limit exceeded"

**Cause**: Too many requests in short time period.

**Solution**:
```bash
# Increase rate limit in config.yaml
security:
  rate_limit_requests_per_minute: 120  # Increase from 60
```

#### 4. "Tool not found"

**Cause**: Tool search returns empty results.

**Solution**:
```bash
# Verify tools database exists
ls -la /home/MrFkry/Agent/tools

# Update path in .env
TOOLS_DB_PATH=/path/to/tools
```

### Debug Mode

Enable debug logging:

```bash
# In .env
LOG_LEVEL=DEBUG

# Or via environment variable
export LOG_LEVEL=DEBUG
python3 server.py
```

### Getting Help

- **Issues**: [GitHub Issues](https://github.com/hexstrike-ai/mcp-server/issues)
- **Discussions**: [GitHub Discussions](https://github.com/hexstrike-ai/mcp-server/discussions)
- **Documentation**: See `docs/` directory

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Disclaimer

⚠️ **IMPORTANT**: This tool is for educational and authorized security testing purposes only. Users are responsible for ensuring they have proper authorization before using any security tools or techniques. The developers are not responsible for any misuse of this software.

## Acknowledgments

- Google Gemini API team
- Model Context Protocol (MCP) developers
- BOAZ Framework contributors
- Black Hat Arsenal community
- Open source security community

---

**Last Updated**: 2025-10-19
**Version**: 1.0.0
**Status**: Production Ready ✅
