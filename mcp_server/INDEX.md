# HexStrike AI MCP Server - Documentation Index

Welcome to the HexStrike AI MCP Server documentation. This index will guide you to the right document based on your needs.

## 📚 Documentation Map

### For First-Time Users

1. **[SUMMARY.md](SUMMARY.md)** - Start here!
   - Executive overview of the project
   - What was built and why
   - Key features and capabilities
   - Quick stats and metrics

2. **[QUICKSTART.md](QUICKSTART.md)** - Get running in 5 minutes
   - Prerequisites checklist
   - Installation steps
   - Basic usage examples
   - Common troubleshooting

### For Developers

3. **[README.md](README.md)** - Complete reference guide
   - Detailed feature descriptions
   - Full API reference for all 9 tools
   - Configuration options
   - Deployment guides
   - Security best practices
   - Troubleshooting guide

4. **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical deep dive
   - System architecture diagrams
   - Component details
   - Data flow diagrams
   - Security architecture
   - Performance considerations
   - Future enhancements

### For System Administrators

5. **Configuration Files**
   - `config.yaml` - Server configuration reference
   - `.env.example` - Environment variables template
   - `docker-compose.yml` - Multi-service orchestration
   - `prometheus.yml` - Metrics configuration

6. **Deployment Scripts**
   - `deploy.sh` - Automated deployment script
   - `Dockerfile` - Container definition
   - `requirements.txt` - Python dependencies

## 🎯 Quick Navigation

### I want to...

#### Get Started Quickly
→ **[QUICKSTART.md](QUICKSTART.md)**

#### Understand What This Does
→ **[SUMMARY.md](SUMMARY.md)** → **[README.md](README.md)**

#### Deploy to Production
→ **[README.md](README.md#deployment)** → **`deploy.sh`**

#### Understand the Architecture
→ **[ARCHITECTURE.md](ARCHITECTURE.md)**

#### Configure the Server
→ **`config.yaml`** → **`.env.example`** → **[README.md](README.md#configuration)**

#### Use the Gemini Client
→ **`gemini_client.py`** → **[README.md](README.md#using-with-gemini-client)**

#### Monitor the System
→ **[README.md](README.md#monitoring)** → **`prometheus.yml`**

#### Troubleshoot Issues
→ **[README.md](README.md#troubleshooting)** → **[QUICKSTART.md](QUICKSTART.md#troubleshooting)**

#### Contribute or Extend
→ **[ARCHITECTURE.md](ARCHITECTURE.md)** → **Source Code Files**

## 📖 Document Descriptions

### SUMMARY.md
**Purpose**: Executive summary and project overview
**Audience**: Everyone
**Length**: Medium (~400 lines)
**Content**:
- What was built
- Key features
- File structure
- Quick examples
- Project statistics

**When to read**: First time learning about the project

### QUICKSTART.md
**Purpose**: Get up and running quickly
**Audience**: New users, beginners
**Length**: Short (~200 lines)
**Content**:
- Prerequisites
- 3-step installation
- Basic usage examples
- Common issues

**When to read**: When you want to start using it immediately

### README.md
**Purpose**: Complete reference documentation
**Audience**: Developers, system administrators
**Length**: Long (~800 lines)
**Content**:
- All features in detail
- Complete API reference
- Configuration guide
- Deployment options
- Security practices
- Comprehensive troubleshooting

**When to read**: When you need detailed information about any feature

### ARCHITECTURE.md
**Purpose**: Technical architecture documentation
**Audience**: Developers, architects
**Length**: Long (~600 lines)
**Content**:
- System architecture diagrams
- Component details
- Data flow
- Security architecture
- Performance optimization
- Scalability considerations

**When to read**: When you need to understand or modify the system internals

## 🗂️ File Organization

### Documentation Files (Markdown)
```
mcp_server/
├── INDEX.md            # This file - documentation navigation
├── SUMMARY.md          # Executive summary
├── README.md           # Complete reference guide
├── QUICKSTART.md       # Quick start guide
└── ARCHITECTURE.md     # Technical architecture
```

### Application Code (Python)
```
mcp_server/
├── server.py           # Main MCP server
├── gemini_client.py    # Gemini API integration
└── middleware.py       # Production middleware
```

### Configuration Files
```
mcp_server/
├── config.yaml         # Server configuration
├── .env.example        # Environment template
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker container
├── docker-compose.yml  # Service orchestration
└── prometheus.yml      # Metrics config
```

### Deployment Scripts
```
mcp_server/
└── deploy.sh           # Automated deployment
```

## 🚀 Common Workflows

### Workflow 1: First Time Setup
1. Read **[SUMMARY.md](SUMMARY.md)** to understand the project
2. Follow **[QUICKSTART.md](QUICKSTART.md)** to install
3. Configure using `.env.example` → `.env`
4. Run `./deploy.sh`
5. Refer to **[README.md](README.md)** for advanced usage

### Workflow 2: Production Deployment
1. Review **[ARCHITECTURE.md](ARCHITECTURE.md)** for system understanding
2. Read **[README.md](README.md#deployment)** deployment section
3. Configure `config.yaml` and `.env` for production
4. Deploy using **`docker-compose.yml`**
5. Setup monitoring per **[README.md](README.md#monitoring)**

### Workflow 3: Development & Extension
1. Study **[ARCHITECTURE.md](ARCHITECTURE.md)** component details
2. Review source code (`server.py`, `gemini_client.py`, `middleware.py`)
3. Understand data flow in **[ARCHITECTURE.md](ARCHITECTURE.md#data-flow)**
4. Make changes and test
5. Update documentation as needed

### Workflow 4: Troubleshooting
1. Check **[QUICKSTART.md](QUICKSTART.md#troubleshooting)** for common issues
2. Consult **[README.md](README.md#troubleshooting)** for detailed solutions
3. Review logs: `tail -f server.log`
4. Check metrics: `http://localhost:9090/metrics`
5. Verify configuration in `config.yaml` and `.env`

## 🔍 Quick Reference

### Essential Links

- **Get API Key**: https://makersuite.google.com/app/apikey
- **MCP Protocol**: https://modelcontextprotocol.io
- **Gemini API Docs**: https://ai.google.dev/docs
- **BOAZ Framework**: ../BOAZ_beta/README.md
- **Tools Database**: ../tools/

### Key Commands

```bash
# Deploy
./deploy.sh

# Run locally
python3 server.py

# Run with Docker
docker-compose up -d

# View logs
tail -f server.log

# Check health
curl http://localhost:9090/health

# View metrics
curl http://localhost:9090/metrics
```

### Configuration Priorities

1. Environment variables (highest)
2. config.yaml file
3. Default values (lowest)

### Port Reference

- **8080**: MCP Server
- **9090**: Metrics/Health
- **6379**: Redis (optional)
- **9091**: Prometheus (optional)
- **3000**: Grafana (optional)

## 📞 Support Resources

### Documentation
- This index (you are here)
- SUMMARY.md - Overview
- README.md - Complete guide
- QUICKSTART.md - Quick start
- ARCHITECTURE.md - Technical details

### Code Examples
- `server.py` - MCP server implementation
- `gemini_client.py` - Gemini integration examples
- `middleware.py` - Middleware patterns

### Community
- GitHub Issues for bugs
- GitHub Discussions for questions
- Email for direct support

## 🎓 Learning Path

### Beginner Path
1. **[SUMMARY.md](SUMMARY.md)** → Understand what this is
2. **[QUICKSTART.md](QUICKSTART.md)** → Get it running
3. Try basic examples
4. Read **[README.md](README.md)** sections as needed

### Intermediate Path
1. **[README.md](README.md)** → Learn all features
2. **[ARCHITECTURE.md](ARCHITECTURE.md)** → Understand design
3. Explore source code
4. Customize configuration

### Advanced Path
1. **[ARCHITECTURE.md](ARCHITECTURE.md)** → Deep technical understanding
2. Study source code in detail
3. Extend with custom tools
4. Contribute improvements

## 📊 Documentation Statistics

- **Total Documentation**: 5 markdown files
- **Total Lines**: ~2,500 lines
- **Code Examples**: 50+
- **Diagrams**: 10+
- **Configuration Examples**: 20+
- **Topics Covered**: 100+

## ✅ Documentation Checklist

Use this checklist to ensure you've read the right docs:

### Before First Use
- [ ] Read SUMMARY.md
- [ ] Read QUICKSTART.md
- [ ] Setup .env file
- [ ] Run deploy.sh

### Before Production
- [ ] Read README.md fully
- [ ] Read ARCHITECTURE.md
- [ ] Review security section
- [ ] Setup monitoring
- [ ] Test thoroughly

### Before Contributing
- [ ] Read ARCHITECTURE.md
- [ ] Understand data flow
- [ ] Review code style
- [ ] Test changes
- [ ] Update docs

## 🔄 Documentation Updates

This documentation is versioned with the codebase.

**Current Version**: 1.0.0
**Last Updated**: 2025-10-19

When updating:
1. Update relevant markdown files
2. Update version numbers
3. Update this index if structure changes
4. Test all examples

---

## Quick Links

- [📝 SUMMARY.md](SUMMARY.md) - Project overview
- [🚀 QUICKSTART.md](QUICKSTART.md) - Get started in 5 minutes
- [📖 README.md](README.md) - Complete documentation
- [🏗️ ARCHITECTURE.md](ARCHITECTURE.md) - Technical architecture
- [⚙️ config.yaml](config.yaml) - Configuration reference

**Need help?** Start with [QUICKSTART.md](QUICKSTART.md) or [README.md](README.md)!
