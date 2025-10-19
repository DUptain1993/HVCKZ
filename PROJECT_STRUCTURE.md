# HexStrike AI - Project Structure

## 📁 Directory Organization

```
/home/MrFkry/Agent/
│
├── 📄 README.md                    # Main project documentation
├── 📄 CLAUDE.md                    # AI assistant instructions
├── 📄 .gitignore                   # Git ignore rules
├── 📄 PROJECT_STRUCTURE.md         # This file
│
├── 🛡️ BOAZ_beta/                   # BOAZ Evasion Framework
│   ├── Boaz.py                     # Main orchestrator
│   ├── requirements.sh             # Dependency installer
│   ├── loaders/                    # 77+ injection techniques
│   ├── encoders/                   # 12+ encoding schemes
│   ├── evader/                     # Anti-emulation
│   ├── obfuscate/                  # Code obfuscation
│   ├── signature/                  # Certificate tools
│   ├── ShellcodeTemplate/          # Loader templates
│   ├── Stardust/                   # PIC converter
│   └── README.md                   # BOAZ documentation
│
├── 🐍 boaz/                        # Python Integration Layer
│   ├── boaz_manager.py             # Main manager with validation
│   ├── loader_reference.py         # Loader metadata (77+)
│   └── encoder_reference.py        # Encoder metadata (12+)
│
├── 🔧 tools/                       # Security Tools Database (1,725+)
│   ├── regions/                    # Regional organization
│   │   ├── USA/                    # 1,000+ tools (2013-2025)
│   │   │   ├── 2013/
│   │   │   ├── 2014/
│   │   │   ├── ...
│   │   │   └── 2025/
│   │   ├── Europe/                 # 400+ tools (2014-2024)
│   │   ├── Asia/                   # 200+ tools (2015-2024)
│   │   ├── Canada/                 # 100+ tools (2023-2024)
│   │   └── MEA/                    # 23 tools (2024)
│   └── categories/                 # Category organization
│       ├── Red Teaming/
│       └── Application Security (AppSec)/
│
├── 🤖 mcp_server/                  # MCP Server with Gemini API
│   ├── 📄 Core Application Files
│   │   ├── server.py               # MCP server (9 tools)
│   │   ├── gemini_client.py        # Gemini API integration
│   │   └── middleware.py           # Production middleware
│   │
│   ├── ⚙️ Configuration Files
│   │   ├── config.yaml             # Server configuration
│   │   ├── .env.example            # Environment template
│   │   └── requirements.txt        # Python dependencies
│   │
│   ├── 🐳 Deployment Files
│   │   ├── Dockerfile              # Container definition
│   │   ├── docker-compose.yml      # Multi-service stack
│   │   ├── prometheus.yml          # Metrics config
│   │   └── deploy.sh               # Deployment script
│   │
│   └── 📚 Documentation
│       ├── README.md               # Complete guide (16KB)
│       ├── QUICKSTART.md           # 5-minute start
│       ├── ARCHITECTURE.md         # Technical details (20KB)
│       ├── SUMMARY.md              # Executive summary (14KB)
│       └── INDEX.md                # Documentation index
│
├── 📚 docs/                        # Comprehensive Documentation
│   ├── UNIFIED_DOCUMENTATION_Part1_System_Overview.md
│   ├── UNIFIED_DOCUMENTATION_Part2_BOAZ_Framework.md
│   ├── UNIFIED_DOCUMENTATION_Part3_Tools_Database_Usage.md
│   └── UNIFIED_DOCUMENTATION_Part4_Advanced_Features_Reference.md
│
├── 📊 knowledge/                   # Knowledge base
│
├── 📝 logs/                        # Log files (gitignored)
├── 💾 cache/                       # Cache directory (gitignored)
└── 📤 output/                      # Output files (gitignored)
```

## 📊 Directory Statistics

### File Count by Type

| Type | Count | Total Size | Description |
|------|-------|------------|-------------|
| Python | 80+ | ~500KB | BOAZ + MCP server |
| Markdown | 15+ | ~200KB | Documentation |
| JSON | 1,725+ | ~50MB | Tools database |
| C/C++ | 100+ | ~2MB | BOAZ loaders |
| Config | 10+ | ~50KB | Configuration |

### Component Sizes

| Component | Files | Size | Lines of Code |
|-----------|-------|------|---------------|
| BOAZ Framework | 100+ | ~5MB | ~15,000 |
| MCP Server | 15 | ~100KB | ~3,500 |
| Tools Database | 1,725+ | ~50MB | N/A (JSON) |
| Documentation | 15+ | ~200KB | ~3,000 |
| Python Layer | 3 | ~20KB | ~800 |

## 🗂️ Key Files Overview

### Root Level

- **README.md**: Main project documentation with overview, quick start, and links
- **CLAUDE.md**: Instructions for AI assistants working with the codebase
- **.gitignore**: Git ignore rules for temporary files, logs, secrets
- **PROJECT_STRUCTURE.md**: This file - comprehensive directory guide

### BOAZ Framework (`BOAZ_beta/`)

**Main Files:**
- `Boaz.py`: Main entry point and orchestrator
- `requirements.sh`: Dependency installation script
- `README.md`: Complete BOAZ documentation

**Key Directories:**
- `loaders/`: 77+ process injection templates
- `encoders/`: Encoding scripts (UUID, AES, XOR, etc.)
- `evader/`: Anti-emulation and sandbox detection
- `obfuscate/`: Source code obfuscation tools
- `signature/`: Certificate and metadata manipulation

### Python Integration (`boaz/`)

- `boaz_manager.py`: Main manager class with security validation
- `loader_reference.py`: Metadata for 77+ loaders
- `encoder_reference.py`: Metadata for 12+ encoders

### Tools Database (`tools/`)

**Structure:**
```
tools/
├── regions/          # Regional organization
│   ├── USA/         # Year-based subdirectories (2013-2025)
│   ├── Europe/      # Year-based subdirectories (2014-2024)
│   ├── Asia/        # Year-based subdirectories (2015-2024)
│   ├── Canada/      # Year-based subdirectories (2023-2024)
│   └── MEA/         # Year-based subdirectories (2024)
└── categories/       # Category-based organization
    ├── Red Teaming/
    └── Application Security (AppSec)/
```

**Format:** Each tool is a JSON file with metadata:
- Tool name, description, authors
- Conference details (event, year, location)
- GitHub URL, tracks, speakers

### MCP Server (`mcp_server/`)

**Application Code:**
- `server.py` (27KB): MCP server with 9 tools
- `gemini_client.py` (10KB): Gemini API integration
- `middleware.py` (15KB): Production features

**Configuration:**
- `config.yaml`: Server settings (logging, security, performance)
- `.env.example`: Environment variables template
- `requirements.txt`: Python package dependencies

**Deployment:**
- `Dockerfile`: Container image definition
- `docker-compose.yml`: Multi-service orchestration
- `prometheus.yml`: Prometheus metrics configuration
- `deploy.sh`: Automated deployment script

**Documentation:**
- `README.md` (16KB): Complete reference
- `QUICKSTART.md` (5KB): 5-minute quick start
- `ARCHITECTURE.md` (20KB): Technical architecture
- `SUMMARY.md` (14KB): Executive summary
- `INDEX.md` (9KB): Documentation navigation

### Documentation (`docs/`)

**Unified Documentation Series:**
1. Part 1: System Overview (38KB)
2. Part 2: BOAZ Framework (35KB)
3. Part 3: Tools Database Usage (37KB)
4. Part 4: Advanced Features (49KB)

Total: ~160KB of comprehensive documentation

## 🎯 Quick Navigation Guide

### I want to...

#### Use BOAZ Framework
→ `BOAZ_beta/README.md` → `BOAZ_beta/Boaz.py`

#### Use MCP Server
→ `mcp_server/QUICKSTART.md` → `mcp_server/deploy.sh`

#### Search Security Tools
→ `tools/regions/` → `mcp_server/` (use tools_search)

#### Understand Architecture
→ `README.md` → `mcp_server/ARCHITECTURE.md`

#### Deploy to Production
→ `mcp_server/README.md` → `mcp_server/docker-compose.yml`

#### Read Documentation
→ `docs/` → `mcp_server/INDEX.md`

## 🔍 File Naming Conventions

### Python Files
- `snake_case.py` for module names
- `PascalCase` for class names
- `snake_case` for function names

### Documentation
- `UPPERCASE.md` for root-level docs (README, CLAUDE)
- `PascalCase.md` for component docs (QuickStart, Architecture)
- `UNIFIED_DOCUMENTATION_PartN_Title.md` for series

### Configuration
- `lowercase.yaml` for config files
- `.lowercase` for hidden config (`.env`, `.gitignore`)
- `lowercase.txt` for dependency lists

### Directories
- `lowercase` for component dirs (boaz, tools, docs)
- `PascalCase` for frameworks (BOAZ_beta)
- `snake_case` for utility dirs (mcp_server)

## 📦 Deployment Artifacts

### Local Deployment
```
Generated during local deployment:
├── venv/                    # Virtual environment
├── logs/                    # Log files
│   └── server.log
├── cache/                   # Cache files
└── output/                  # Generated payloads
```

### Docker Deployment
```
Generated by Docker Compose:
├── prometheus-data/         # Prometheus storage
├── grafana-data/           # Grafana storage
└── redis-data/             # Redis persistence
```

## 🧹 Cleanup Guidelines

### Always Gitignore
- `venv/` - Virtual environments
- `__pycache__/` - Python cache
- `*.log` - Log files
- `cache/` - Cache directory
- `output/` - Generated files
- `.env` - Environment secrets

### Can Be Committed
- `*.md` - Documentation
- `*.py` - Source code
- `*.yaml` - Configuration templates
- `.env.example` - Environment template
- `requirements.txt` - Dependencies

### Should Be Backed Up (but not committed)
- `logs/` - Important for debugging
- `output/` - Generated payloads (if valuable)
- `.env` - Contains secrets (backup securely)

## 📈 Growth Statistics

### Current State (v2.0.0)
- **Total Files**: ~2,000+
- **Total Size**: ~60MB
- **Documentation**: 15+ files, ~200KB
- **Code**: 100+ files, ~2MB
- **Database**: 1,725+ files, ~50MB

### Components
- **BOAZ**: 100+ files, ~5MB
- **MCP Server**: 15 files, ~100KB
- **Tools DB**: 1,725+ files, ~50MB
- **Docs**: 15 files, ~200KB

## 🔐 Security Considerations

### Sensitive Files (Never Commit)
- `.env` - Contains API keys
- `*.key` - Private keys
- `*.pem` - Certificates
- `*secret*` - Any secrets
- `*password*` - Credentials

### Read-Only Data
- `BOAZ_beta/` - Framework code
- `tools/` - Tools database
- Docker mounts these as read-only

### Writable Directories
- `logs/` - Application logs
- `cache/` - Temporary cache
- `output/` - Generated files
- `mcp_server/venv/` - Virtual env

## 🚀 Quick Commands

### Navigate
```bash
cd /home/MrFkry/Agent          # Project root
cd BOAZ_beta                    # BOAZ framework
cd mcp_server                   # MCP server
cd tools/regions/USA/2024       # Latest US tools
cd docs                         # Documentation
```

### Find Files
```bash
find . -name "*.py" | wc -l     # Count Python files
find . -name "*.md" | wc -l     # Count markdown files
find . -name "*.json" | wc -l   # Count JSON files
find . -type d | wc -l          # Count directories
```

### Disk Usage
```bash
du -sh BOAZ_beta/              # BOAZ size
du -sh tools/                  # Tools DB size
du -sh mcp_server/             # MCP server size
du -sh docs/                   # Docs size
```

## 📋 Maintenance Checklist

### Regular Tasks
- [ ] Update tools database with new Black Hat Arsenal tools
- [ ] Review and update documentation
- [ ] Clean logs directory (`logs/`)
- [ ] Clean cache directory (`cache/`)
- [ ] Update Python dependencies
- [ ] Review .gitignore patterns

### Monthly Tasks
- [ ] Security audit of secrets
- [ ] Backup important output files
- [ ] Review disk usage
- [ ] Update documentation versions
- [ ] Test deployment scripts

### Quarterly Tasks
- [ ] Full documentation review
- [ ] Dependency security updates
- [ ] Performance optimization
- [ ] Architecture review

---

**Version**: 2.0.0
**Last Updated**: 2025-10-19
**Maintained By**: HexStrike AI Team
