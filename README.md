# HexStrike AI - Comprehensive Cybersecurity Platform

**Advanced multi-layered evasion framework with integrated security tools database and MCP server**

[![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)](https://github.com/hexstrike-ai)
[![Tools](https://img.shields.io/badge/tools-1,725+-green.svg)](tools/)
[![MCP](https://img.shields.io/badge/MCP-Gemini%20Compatible-orange.svg)](mcp_server/)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](LICENSE)

## 🎯 Overview

HexStrike AI is a comprehensive cybersecurity research platform that integrates:

- 🛡️ **BOAZ Evasion Framework**: 77+ loaders, 12+ encoding schemes, LLVM obfuscation
- 🔧 **Security Tools Database**: 1,725+ curated tools from Black Hat Arsenal (2013-2025)
- 🤖 **MCP Server**: Production-ready server with Gemini API integration
- 📊 **Strategic Task Generation**: AI-powered planning for security engagements

## 📁 Project Structure

```
/home/MrFkry/Agent/
├── BOAZ_beta/              # BOAZ Evasion Framework
│   ├── Boaz.py            # Main entry point
│   ├── loaders/           # 77+ process injection techniques
│   ├── encoders/          # 12+ encoding schemes
│   ├── evader/            # Anti-emulation techniques
│   └── README.md          # BOAZ documentation
│
├── boaz/                  # Python Integration Layer
│   ├── boaz_manager.py    # Manager with security validation
│   ├── loader_reference.py
│   └── encoder_reference.py
│
├── tools/                 # Security Tools Database
│   ├── regions/           # USA, Europe, Asia, Canada, MEA
│   │   ├── USA/          # 1,000+ tools (2013-2025)
│   │   ├── Europe/       # 400+ tools (2014-2024)
│   │   ├── Asia/         # 200+ tools (2015-2024)
│   │   ├── Canada/       # 100+ tools (2023-2024)
│   │   └── MEA/          # 23 tools (2024)
│   └── categories/        # Red Teaming, AppSec
│
├── mcp_server/            # MCP Server with Gemini API
│   ├── server.py         # MCP server (9 tools)
│   ├── gemini_client.py  # Gemini integration
│   ├── middleware.py     # Production middleware
│   ├── config.yaml       # Configuration
│   ├── deploy.sh         # Deployment script
│   ├── README.md         # Complete guide
│   ├── QUICKSTART.md     # Quick start
│   └── ARCHITECTURE.md   # Architecture docs
│
├── docs/                  # Documentation
│   ├── UNIFIED_DOCUMENTATION_Part1_System_Overview.md
│   ├── UNIFIED_DOCUMENTATION_Part2_BOAZ_Framework.md
│   ├── UNIFIED_DOCUMENTATION_Part3_Tools_Database_Usage.md
│   └── UNIFIED_DOCUMENTATION_Part4_Advanced_Features_Reference.md
│
├── logs/                  # Log files
├── cache/                 # Cache directory
├── output/                # Output files
│
├── CLAUDE.md              # AI assistant instructions
└── README.md              # This file
```

## 🚀 Quick Start

### 1. BOAZ Framework

Generate evasive payloads for security research:

```bash
cd BOAZ_beta
bash requirements.sh  # Install dependencies

# Basic usage
python3 Boaz.py -f input.exe -o output.exe -t donut -l 16 -e uuid -c akira
```

[📖 Full BOAZ Documentation](BOAZ_beta/README.md)

### 2. MCP Server with Gemini API

Production-ready server for AI-powered security operations:

```bash
cd mcp_server

# Setup
cp .env.example .env
nano .env  # Add GEMINI_API_KEY

# Deploy
./deploy.sh
```

[📖 MCP Server Documentation](mcp_server/README.md)

### 3. Security Tools Database

Search 1,725+ security tools:

```bash
# Tools are organized by region and year
ls tools/regions/USA/2024/

# Search via MCP server (once deployed)
# Use tools_search tool with your query
```

[📖 Tools Database Documentation](docs/UNIFIED_DOCUMENTATION_Part3_Tools_Database_Usage.md)

## 📚 Documentation

### Quick Links

- **[BOAZ Framework Guide](BOAZ_beta/README.md)** - Complete BOAZ documentation
- **[MCP Server Guide](mcp_server/README.md)** - MCP server with Gemini API
- **[Quick Start](mcp_server/QUICKSTART.md)** - Get running in 5 minutes
- **[Architecture](mcp_server/ARCHITECTURE.md)** - Technical deep dive

### Comprehensive Documentation

Located in `docs/` directory:

1. **[System Overview](docs/UNIFIED_DOCUMENTATION_Part1_System_Overview.md)**
   - Platform architecture
   - Component overview
   - Integration patterns

2. **[BOAZ Framework](docs/UNIFIED_DOCUMENTATION_Part2_BOAZ_Framework.md)**
   - 77+ loaders detailed
   - Encoding schemes
   - Evasion techniques

3. **[Tools Database Usage](docs/UNIFIED_DOCUMENTATION_Part3_Tools_Database_Usage.md)**
   - Database structure
   - Search capabilities
   - Tool categories

4. **[Advanced Features](docs/UNIFIED_DOCUMENTATION_Part4_Advanced_Features_Reference.md)**
   - Advanced usage patterns
   - API reference
   - Best practices

## 🔧 Key Features

### BOAZ Evasion Framework

- **77+ Process Injection Loaders**
  - Syscall-based loaders (1-34, 48-49, 51-52, 57)
  - Stealth injection techniques (19-20, 26-28, 32, 37-38)
  - Threadless execution primitives (1, 39-40, 73-77)
  - Memory guard evasion (48-49, 51-52, 54, 57)

- **12+ Encoding Schemes**
  - UUID, XOR, MAC, IPv4
  - Base45, Base58, Base64
  - AES, AES2, DES, ChaCha20, RC4

- **LLVM Obfuscation**
  - Pluto compiler (BCF, FLA, GLE, MBA, SUB)
  - Akira compiler (advanced CFG, string encryption)

### MCP Server

- **9 Production Tools**
  - BOAZ payload generation
  - Binary analysis
  - Tools database search
  - Strategic task planning
  - System monitoring

- **Production Features**
  - Rate limiting (60 req/min)
  - Error handling
  - Prometheus metrics
  - Docker deployment
  - Comprehensive logging

### Security Tools Database

- **1,725+ Tools** from Black Hat Arsenal
- **5 Regions**: USA, Europe, Asia, Canada, MEA
- **13 Years**: 2013-2025 coverage
- **Categories**: Red Teaming, Blue Team, Web/AppSec, OSINT

## 🛡️ Security Notice

⚠️ **IMPORTANT**: This repository contains defensive security tools for educational and research purposes only.

- BOAZ is designed for **antivirus testing** and **security research**
- All work must be conducted **ethically and legally**
- Always use in **isolated environments**
- Obtain **proper authorization** before testing
- Never deploy to **production systems**

## 📊 Statistics

- **BOAZ Loaders**: 77+
- **Encoding Schemes**: 12+
- **Security Tools**: 1,725+
- **MCP Tools**: 9
- **Documentation**: 2,500+ lines
- **Code**: 3,500+ lines
- **Regions Covered**: 5
- **Years Covered**: 13 (2013-2025)

## 🎓 Use Cases

### Red Team Operations
- Penetration testing
- Adversary simulation
- Evasion technique research
- Payload development

### Blue Team Defense
- AV/EDR testing
- Detection rule development
- Security monitoring
- Incident response preparation

### Security Research
- Evasion technique analysis
- Tool development
- Academic research
- Security training

## 🔗 Related Projects

- **BOAZ Framework**: Multi-layered evasion tool
- **Black Hat Arsenal**: Security tools showcase
- **Model Context Protocol**: AI tool integration standard
- **Google Gemini**: Advanced AI capabilities

## 🤝 Contributing

Contributions are welcome! Areas for contribution:

- New BOAZ loaders
- Additional encoding schemes
- Tools database updates
- Documentation improvements
- MCP tool enhancements

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- BOAZ Framework contributors
- Black Hat Arsenal community
- MCP protocol developers
- Google Gemini team
- Open source security community

## 📞 Support

- **Documentation**: See `docs/` and `mcp_server/` directories
- **Issues**: Report on GitHub
- **Discussions**: Community forums
- **Email**: Contact maintainers

---

**⚠️ Disclaimer**: This tool is for educational and authorized testing purposes only. Users are responsible for ensuring they have proper authorization before using any security tools or techniques. The developers are not responsible for any misuse of this software.

**🔒 Ethical Use**: Always follow responsible disclosure practices and ensure you have proper authorization before conducting any security assessments.

---

**Version**: 2.0.0
**Last Updated**: 2025-10-19
**Status**: Production Ready ✅
