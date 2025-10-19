# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is **HexStrike AI**, a comprehensive cybersecurity research platform that integrates:
- **BOAZ Evasion Framework** - Advanced multi-layered evasion tool for defensive security research and AV testing
- **Security Tools Database** - 1,725+ curated security tools from Black Hat Arsenal (2013-2025) across 5 global regions
- **Python Integration Layer** - Manager classes that integrate BOAZ with the broader ecosystem

**IMPORTANT SECURITY NOTICE**: This repository contains defensive security tools for educational and research purposes. The BOAZ framework is designed for antivirus testing, security research, and understanding evasion techniques. All work must be conducted ethically and legally.

## Core Architecture

### 1. BOAZ Evasion Framework (`BOAZ_beta/`)
The primary component is the BOAZ (Bypass, Obfuscate, Adapt, Zero-trace) framework written in C, C++, Python, and Assembly.

**Key Components**:
- `Boaz.py` - Main entry point and orchestrator
- `loaders/` - 77+ process injection and code execution techniques
- `encoders/` - 12+ encoding schemes (UUID, XOR, MAC, IPv4, Base45/64/58, AES, DES, ChaCha20, RC4)
- `evader/` - Anti-emulation and heuristic evasion techniques
- `obfuscate/` - Code obfuscation utilities
- `signature/` - Signature and certificate manipulation tools

**Compilation Pipeline**:
- Three compiler options: `mingw` (default), `pluto` (LLVM obfuscation), `akira` (LLVM obfuscation)
- LLVM-based obfuscation including control flow flattening, string encryption, and MBA
- Position-independent code (PIC) converters: Donut, PE2SH, RC4, Amber, Shoggoth, Stardust

### 2. Python Integration Layer (`boaz/`)
Python package that provides programmatic access to BOAZ functionality:

- `boaz_manager.py` - Main manager class with security validation
  - `BOAZManager.generate_payload()` - Generate evasive payloads with comprehensive validation
  - `BOAZManager.analyze_binary()` - Binary analysis including entropy calculation
  - `BOAZManager.list_loaders()` - List available process injection loaders
  - `BOAZManager.list_encoders()` - List encoding schemes
- `loader_reference.py` - Definitions for 77+ loaders
- `encoder_reference.py` - Encoding scheme metadata

### 3. Security Tools Database (`tools/`)
Structured database containing 1,725+ security tools organized by:
- **Regions**: USA, Europe, Asia, Canada, MEA
- **Years**: 2013-2025
- **Categories**: Application Security (AppSec), Red Teaming

Each tool is stored as a JSON file with metadata including:
- Tool name, description, authors
- Conference presentation details
- GitHub repository links
- Technical capabilities

## Common Development Commands

### BOAZ Framework Usage

**Prerequisites**:
```bash
cd BOAZ_beta
bash requirements.sh  # Install dependencies (LLVM, MingW, CMake, etc.)
```

**Basic payload generation**:
```bash
python3 Boaz.py -f <input.exe> -o <output.exe> -t donut -l 16 -e uuid -c akira
```

**Using the compiled ELF binary** (after building):
```bash
./Boaz -f <input.exe> -o <output.exe> -t donut -l 1 -c pluto -e aes -a
```

**Docker-based usage** (recommended to avoid dependency issues):
```bash
# Pull and run Docker container
sudo docker pull mmttxx20/boaz-builder:latest
sudo docker run --rm -it \
  --entrypoint /bin/bash \
  -v "$HOME:/host_home" \
  -v "$PWD:/boaz/output" \
  --shm-size=1024M \
  --name boaz_built \
  mmttxx20/boaz-builder

# Inside container
python3 Boaz.py -f /host_home/payload.exe -o ./output/result.exe -t donut -l 16 -e uuid -c akira
```

**Key BOAZ Parameters**:
- `-f` - Input binary (PE or .bin)
- `-o` - Output file path
- `-t` - Shellcode generator: `donut`, `pe2sh`, `rc4`, `amber`, `shoggoth`
- `-l` - Loader number (1-77)
- `-e` - Encoding: `uuid`, `xor`, `mac`, `ipv4`, `base45`, `base64`, `base58`, `aes`, `des`, `chacha`, `rc4`, `aes2`
- `-c` - Compiler: `mingw`, `pluto`, `akira`
- `-obf` - Enable source code obfuscation
- `-a` - Enable anti-emulation checks
- `-u` - Enable API unhooking
- `-etw` - Enable ETW patching
- `-sleep` - Add sleep obfuscation with random timing
- `-dream [ms]` - Stack encryption during sleep (default 1500ms)
- `-entropy {1,2}` - Entropy reduction (1=null bytes, 2=pokemon names)
- `-dll` - Output as DLL (use with rundll32.exe)
- `-cpl` - Output as CPL (use with control.exe)

### Python Integration Usage

```python
from boaz.boaz_manager import BOAZManager

# Initialize manager (automatically finds BOAZ_beta directory)
manager = BOAZManager()

# Generate payload
result = manager.generate_payload({
    "input_file": "payload.exe",
    "output_file": "output/evasive_payload.exe",
    "loader": 16,
    "encoding": "uuid",
    "compiler": "akira",
    "shellcode_type": "donut",
    "obfuscate": True,
    "anti_emulation": True,
    "etw": True
})

# Analyze binary entropy
analysis = manager.analyze_binary("output/evasive_payload.exe")
print(analysis["entropy"])  # Should be < 7.5 for good evasion

# List available loaders
loaders = manager.list_loaders(category="syscall")
```

### Testing

The framework is designed for testing against:
- Desktop AVs: Windows Defender, Norton, BitDefender, Sophos, ESET, etc.
- EDRs: Kaspersky, Sophos EDR, and others
- Test environments: Windows 11 Enterprise, Windows 10, Windows Server 2022

**Always test in isolated VMs** and never deploy to production systems.

## Key Implementation Details

### Loader Categories (77+ loaders)
Loaders are categorized by technique:
- **Syscall loaders** (1-34, 48-49, 51-52, 57): Direct/indirect syscalls, custom call stacks, Halo's Gate
- **Stealth injection** (19-20, 26-28, 32, 37-38): Advanced memory guard evasion techniques
- **Threadless execution** (1, 39-40, 73-77): Novel execution primitives without CreateThread
- **Classic API** (15-16, 18, 24): Standard Windows API calls for baseline testing
- **DLL techniques** (19, 38, 63): DLL overloading and phantom DLL execution
- **Memory guard evasion** (48-49, 51-52, 54, 57, 60-61, 69): Sifu breakpoint handler with various triggers

### Notable Advanced Techniques
- **Loader 1**: Proxy syscall with custom call stack + threadless execution
- **Loader 22**: VEH→VCH logic with manual handler removal
- **Loader 61**: Page guard exception to set debug registers without NtGetContextThread
- **Loader 65**: Advanced VMT hooking with custom module loader
- **Loader 73-77**: Threadless process injection variants (VT pointer, JIT, PEB entrypoint)

### Encoding Strength Recommendations
- **Low detection risk**: UUID, MAC, IPv4 (format-based)
- **Medium strength**: XOR, RC4, Base encodings
- **High strength**: AES, ChaCha20, DES
- **Special**: `aes2` uses divide-and-conquer to bypass logical path hijacking

### LLVM Obfuscation Passes
**Pluto compiler** (`-c pluto -mllvm "..."`):
- `bcf` - Bogus Control Flow
- `fla` - Control Flow Flattening
- `gle` - Global Variable Encryption
- `mba` - Mixed-Boolean Arithmetic
- `sub` - Instruction Substitutions

**Akira compiler** (`-c akira`):
- Indirect jumps with encrypted targets
- Encrypted indirect function calls
- String encryption
- Procedure-level control flow flattening

## File Organization

```
/home/MrFkry/Agent/
├── BOAZ_beta/              # Main BOAZ framework (C/C++/Python/ASM)
│   ├── Boaz.py            # Primary entry point
│   ├── requirements.sh     # Dependency installation script
│   ├── loaders/           # 77+ loader templates
│   ├── encoders/          # Encoding scripts (bin2uuid.py, bin2aes.py, etc.)
│   ├── evader/            # Anti-emulation techniques
│   ├── obfuscate/         # Source code obfuscation
│   ├── c++/               # C++ implementations
│   ├── ShellcodeTemplate/ # Loader templates
│   └── signature/         # Certificate and metadata tools
├── boaz/                  # Python integration package
│   ├── boaz_manager.py    # Main manager with security validation
│   ├── loader_reference.py # Loader metadata
│   └── encoder_reference.py # Encoder metadata
├── tools/                 # 1,725+ tool database
│   ├── regions/           # By region (USA, Europe, Asia, Canada, MEA)
│   └── categories/        # By category (AppSec, Red Teaming)
└── UNIFIED_DOCUMENTATION.md # Comprehensive documentation (40K+ tokens)
```

## Security and Validation

The `BOAZManager` class implements comprehensive security validation:

1. **Path Traversal Protection**: All file paths validated to prevent `..` attacks
2. **File Size Limits**: 100MB maximum to prevent DoS
3. **Input Sanitization**: Dangerous characters (`; | & $ \` ( ) < >`) rejected
4. **Parameter Validation**: Strict type checking for loader numbers (1-77), encoding types, compilers
5. **Subprocess Timeout**: 5-minute timeout to prevent hanging operations

Always use the `BOAZManager` for programmatic access rather than calling `Boaz.py` directly.

## Environment Setup

**Required Environment Variable** (optional):
```bash
export BOAZ_PATH="/path/to/BOAZ_beta"
```

If not set, the manager will automatically search for `BOAZ_beta` in the parent directory.

## Notes for Claude Code

1. **Security First**: This repository contains offensive security research tools. Only assist with defensive security analysis, educational use, and understanding evasion techniques. Never help develop malicious payloads.

2. **BOAZ is Research-Focused**: The framework is designed for understanding AV/EDR detection mechanisms, not for malicious use. All assistance should be framed in the context of security research and testing.

3. **Large Codebase**: BOAZ_beta contains extensive C/C++ code. The Python integration layer (`boaz/`) provides a safer, validated interface.

4. **Tools Database**: The 1,725+ tool collection is read-only metadata for research and reference. Tools should be reviewed for their defensive security value.

5. **Complex Build Process**: BOAZ requires LLVM, MingW, Wine, and other dependencies. Use Docker when possible for reproducible builds.

6. **Entropy Analysis**: When analyzing or generating payloads, always check entropy. Target < 6.5 for good evasion, use `-entropy 1` or `-entropy 2` if needed.
