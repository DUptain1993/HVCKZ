#!/usr/bin/env python3
"""
HexStrike AI MCP Server - Production Ready
Model Context Protocol Server with Gemini API Integration

This server provides access to:
- BOAZ Evasion Framework (77+ loaders, 12+ encoders)
- Security Tools Database (1,725+ tools)
- Strategic Task Generation
- Advanced tool orchestration
"""

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime

# MCP SDK imports
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    LoggingLevel
)

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

# Import HexStrike modules
try:
    from boaz.boaz_manager import BOAZManager
    from boaz.loader_reference import LOADERS
    from boaz.encoder_reference import ENCODERS
except ImportError:
    logging.warning("BOAZ modules not found. Some features will be unavailable.")
    BOAZ_AVAILABLE = False
else:
    BOAZ_AVAILABLE = True

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/home/MrFkry/Agent/mcp_server/server.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("hexstrike-mcp")

# Initialize MCP Server
app = Server("hexstrike-ai")

# Global state
class ServerState:
    """Maintain server state across requests"""
    def __init__(self):
        self.boaz_manager = None
        self.tools_db_path = "/home/MrFkry/Agent/tools"
        self.request_count = 0
        self.start_time = datetime.now()

    def initialize(self):
        """Initialize server components"""
        if BOAZ_AVAILABLE:
            try:
                self.boaz_manager = BOAZManager()
                logger.info("BOAZ Manager initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize BOAZ Manager: {e}")

state = ServerState()

# ============================================================================
# MCP Tool Definitions
# ============================================================================

@app.list_tools()
async def list_tools() -> List[Tool]:
    """List all available tools in the HexStrike AI system"""
    tools = [
        Tool(
            name="boaz_generate_payload",
            description="Generate evasive payload using BOAZ framework with advanced multi-layered evasion techniques. Supports 77+ loaders, 12+ encoding schemes, and LLVM obfuscation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "input_file": {
                        "type": "string",
                        "description": "Path to input binary (PE) or shellcode (.bin)"
                    },
                    "output_file": {
                        "type": "string",
                        "description": "Path for output evasive payload"
                    },
                    "loader": {
                        "type": "integer",
                        "description": "Loader number (1-77). Example: 1=Proxy syscall, 16=Classic API, 37=Stealth, 77=Ultimate threadless",
                        "minimum": 1,
                        "maximum": 77
                    },
                    "encoding": {
                        "type": "string",
                        "enum": ["uuid", "xor", "mac", "ipv4", "base45", "base64", "base58", "aes", "des", "chacha", "rc4", "aes2"],
                        "description": "Payload encoding scheme"
                    },
                    "compiler": {
                        "type": "string",
                        "enum": ["mingw", "pluto", "akira"],
                        "description": "Compiler choice: mingw (default), pluto (LLVM obfuscation), akira (advanced LLVM)"
                    },
                    "shellcode_type": {
                        "type": "string",
                        "enum": ["donut", "pe2sh", "rc4", "amber", "shoggoth", "stardust"],
                        "description": "Shellcode generator type"
                    },
                    "obfuscate": {
                        "type": "boolean",
                        "description": "Enable source code obfuscation"
                    },
                    "anti_emulation": {
                        "type": "boolean",
                        "description": "Enable anti-emulation checks"
                    },
                    "etw": {
                        "type": "boolean",
                        "description": "Enable ETW (Event Tracing for Windows) patching"
                    },
                    "api_unhooking": {
                        "type": "boolean",
                        "description": "Enable API unhooking"
                    },
                    "sleep": {
                        "type": "boolean",
                        "description": "Enable sleep obfuscation"
                    },
                    "entropy": {
                        "type": "integer",
                        "enum": [1, 2],
                        "description": "Entropy reduction: 1=null bytes, 2=pokemon names"
                    }
                },
                "required": ["input_file", "output_file"]
            }
        ),
        Tool(
            name="boaz_list_loaders",
            description="List all available BOAZ process injection loaders with their capabilities and categories",
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": ["syscall", "stealth", "memory_guard", "threadless", "all"],
                        "description": "Filter loaders by category"
                    }
                }
            }
        ),
        Tool(
            name="boaz_list_encoders",
            description="List all available encoding schemes with strength ratings and use cases",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="boaz_analyze_binary",
            description="Analyze binary file for entropy, signatures, and evasion potential",
            inputSchema={
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to binary file to analyze"
                    }
                },
                "required": ["file_path"]
            }
        ),
        Tool(
            name="tools_search",
            description="Search the comprehensive security tools database (1,725+ tools from Black Hat Arsenal 2013-2025)",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query string"
                    },
                    "region": {
                        "type": "string",
                        "enum": ["USA", "Europe", "Asia", "Canada", "MEA", "all"],
                        "description": "Filter by geographic region"
                    },
                    "year": {
                        "type": "string",
                        "description": "Filter by year (2013-2025)"
                    },
                    "category": {
                        "type": "string",
                        "enum": ["Red Teaming", "Blue Team", "Web/AppSec", "Reverse Engineering", "OSINT", "all"],
                        "description": "Filter by tool category"
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of results to return",
                        "default": 10
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="tools_get_statistics",
            description="Get comprehensive statistics about the tools database including distribution by region, year, and category",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="strategic_task_generate",
            description="Generate strategic task plan for security engagement using predefined strategies",
            inputSchema={
                "type": "object",
                "properties": {
                    "strategy": {
                        "type": "string",
                        "enum": ["static_evasion", "dynamic_evasion", "maximum_stealth", "anti_forensics", "custom"],
                        "description": "Evasion strategy to use"
                    },
                    "target_info": {
                        "type": "object",
                        "description": "Target system information (OS, services, security controls)",
                        "properties": {
                            "os": {"type": "string"},
                            "av_edr": {"type": "string"},
                            "services": {"type": "array", "items": {"type": "string"}}
                        }
                    },
                    "custom_params": {
                        "type": "object",
                        "description": "Custom parameters for task generation"
                    }
                },
                "required": ["strategy"]
            }
        ),
        Tool(
            name="system_health",
            description="Get system health status, metrics, and current load",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="execute_reconnaissance",
            description="Execute reconnaissance phase using installed tools (nmap, masscan, httpx, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "target": {
                        "type": "string",
                        "description": "Target IP, domain, or CIDR range"
                    },
                    "scan_type": {
                        "type": "string",
                        "enum": ["quick", "full", "stealth"],
                        "description": "Type of reconnaissance scan"
                    },
                    "tools": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Specific tools to use (nmap, masscan, httpx, nuclei, etc.)"
                    }
                },
                "required": ["target"]
            }
        )
    ]

    return tools

# ============================================================================
# Tool Implementations
# ============================================================================

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> List[TextContent]:
    """Handle tool execution requests"""
    state.request_count += 1
    logger.info(f"Tool call: {name} | Request #{state.request_count}")

    try:
        if name == "boaz_generate_payload":
            return await handle_boaz_generate_payload(arguments)
        elif name == "boaz_list_loaders":
            return await handle_boaz_list_loaders(arguments)
        elif name == "boaz_list_encoders":
            return await handle_boaz_list_encoders(arguments)
        elif name == "boaz_analyze_binary":
            return await handle_boaz_analyze_binary(arguments)
        elif name == "tools_search":
            return await handle_tools_search(arguments)
        elif name == "tools_get_statistics":
            return await handle_tools_statistics(arguments)
        elif name == "strategic_task_generate":
            return await handle_strategic_task(arguments)
        elif name == "system_health":
            return await handle_system_health(arguments)
        elif name == "execute_reconnaissance":
            return await handle_reconnaissance(arguments)
        else:
            return [TextContent(
                type="text",
                text=f"Unknown tool: {name}"
            )]
    except Exception as e:
        logger.error(f"Error executing tool {name}: {e}", exc_info=True)
        return [TextContent(
            type="text",
            text=f"Error executing {name}: {str(e)}"
        )]

# ============================================================================
# Tool Handlers
# ============================================================================

async def handle_boaz_generate_payload(args: Dict[str, Any]) -> List[TextContent]:
    """Generate evasive payload using BOAZ framework"""
    if not BOAZ_AVAILABLE or not state.boaz_manager:
        return [TextContent(
            type="text",
            text="BOAZ framework is not available. Please ensure BOAZ_beta is properly installed."
        )]

    try:
        # Prepare configuration
        config = {
            "input_file": args["input_file"],
            "output_file": args["output_file"],
            "loader": args.get("loader", 16),
            "encoding": args.get("encoding", "uuid"),
            "compiler": args.get("compiler", "mingw"),
            "shellcode_type": args.get("shellcode_type", "donut"),
            "obfuscate": args.get("obfuscate", False),
            "anti_emulation": args.get("anti_emulation", False),
            "etw": args.get("etw", False),
            "api_unhooking": args.get("api_unhooking", False),
            "sleep": args.get("sleep", False),
            "entropy": args.get("entropy", 0)
        }

        # Generate payload
        result = state.boaz_manager.generate_payload(config)

        if result.get("success"):
            response = {
                "status": "success",
                "output_file": config["output_file"],
                "configuration": config,
                "entropy_score": result.get("entropy_score", "N/A"),
                "file_size": result.get("file_size", "N/A"),
                "generation_time": result.get("generation_time", "N/A")
            }
        else:
            response = {
                "status": "failed",
                "error": result.get("error", "Unknown error"),
                "configuration": config
            }

        return [TextContent(
            type="text",
            text=json.dumps(response, indent=2)
        )]

    except Exception as e:
        logger.error(f"Error in boaz_generate_payload: {e}")
        return [TextContent(
            type="text",
            text=f"Error generating payload: {str(e)}"
        )]

async def handle_boaz_list_loaders(args: Dict[str, Any]) -> List[TextContent]:
    """List available BOAZ loaders"""
    category = args.get("category", "all")

    loaders_info = {
        "syscall": list(range(1, 35)) + [48, 49, 51, 52, 57],
        "stealth": [19, 20, 22, 26, 27, 28, 31, 32, 33, 37, 38, 39, 40, 41, 56, 63],
        "memory_guard": [48, 49, 51, 52, 54, 57],
        "threadless": [1, 39, 40, 65, 66, 67, 69, 73, 74, 75, 76, 77]
    }

    if category == "all":
        response = {"total_loaders": 77, "categories": loaders_info}
    else:
        response = {
            "category": category,
            "loaders": loaders_info.get(category, [])
        }

    return [TextContent(
        type="text",
        text=json.dumps(response, indent=2)
    )]

async def handle_boaz_list_encoders(args: Dict[str, Any]) -> List[TextContent]:
    """List available encoding schemes"""
    encoders = {
        "uuid": {"strength": "medium", "speed": "fast", "use_case": "Low entropy, legitimate format"},
        "xor": {"strength": "low", "speed": "very_fast", "use_case": "Quick obfuscation"},
        "mac": {"strength": "medium", "speed": "fast", "use_case": "Network-themed obfuscation"},
        "ipv4": {"strength": "medium", "speed": "fast", "use_case": "Network-related obfuscation"},
        "base45": {"strength": "low", "speed": "fast", "use_case": "Alternative encoding"},
        "base58": {"strength": "low", "speed": "fast", "use_case": "Alternative encoding"},
        "base64": {"strength": "low", "speed": "fast", "use_case": "Standard encoding"},
        "aes": {"strength": "high", "speed": "medium", "use_case": "Strong encryption"},
        "aes2": {"strength": "high", "speed": "medium", "use_case": "Bypass logical path hijacking"},
        "des": {"strength": "medium", "speed": "medium", "use_case": "System API-based encryption"},
        "chacha20": {"strength": "high", "speed": "fast", "use_case": "Modern encryption"},
        "rc4": {"strength": "medium", "speed": "fast", "use_case": "System API-based encryption"}
    }

    return [TextContent(
        type="text",
        text=json.dumps(encoders, indent=2)
    )]

async def handle_boaz_analyze_binary(args: Dict[str, Any]) -> List[TextContent]:
    """Analyze binary file"""
    file_path = args["file_path"]

    if not os.path.exists(file_path):
        return [TextContent(
            type="text",
            text=f"File not found: {file_path}"
        )]

    try:
        # Calculate entropy
        with open(file_path, 'rb') as f:
            data = f.read()

        file_size = len(data)
        entropy = calculate_entropy(data)

        analysis = {
            "file_path": file_path,
            "file_size": file_size,
            "entropy": round(entropy, 3),
            "entropy_assessment": "High (likely packed/encrypted)" if entropy > 7.5 else "Normal" if entropy > 6.5 else "Low (good for evasion)",
            "recommendation": "Consider entropy reduction" if entropy > 7.0 else "Entropy is acceptable"
        }

        return [TextContent(
            type="text",
            text=json.dumps(analysis, indent=2)
        )]

    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Error analyzing binary: {str(e)}"
        )]

async def handle_tools_search(args: Dict[str, Any]) -> List[TextContent]:
    """Search security tools database"""
    query = args["query"]
    region = args.get("region", "all")
    year = args.get("year")
    category = args.get("category", "all")
    limit = args.get("limit", 10)

    results = []
    tools_path = Path(state.tools_db_path)

    try:
        # Search through regions
        regions_path = tools_path / "regions"
        if regions_path.exists():
            for region_dir in regions_path.iterdir():
                if not region_dir.is_dir():
                    continue

                # Filter by region
                if region != "all" and region_dir.name != region:
                    continue

                # Search through years
                for year_dir in region_dir.iterdir():
                    if not year_dir.is_dir() or year_dir.name == "README.md":
                        continue

                    # Filter by year
                    if year and year_dir.name != year:
                        continue

                    # Search JSON files
                    for json_file in year_dir.glob("*.json"):
                        try:
                            with open(json_file, 'r', encoding='utf-8') as f:
                                tool_data = json.load(f)

                            # Simple search in tool name and description
                            tool_name = tool_data.get("Tool Name", "").lower()
                            description = tool_data.get("Description", "").lower()

                            if query.lower() in tool_name or query.lower() in description:
                                results.append({
                                    "tool_name": tool_data.get("Tool Name"),
                                    "description": tool_data.get("Description"),
                                    "year": tool_data.get("Year"),
                                    "region": tool_data.get("Location"),
                                    "github_url": tool_data.get("Github URL"),
                                    "speakers": tool_data.get("Speakers", [])
                                })

                            if len(results) >= limit:
                                break

                        except Exception as e:
                            logger.warning(f"Error reading {json_file}: {e}")
                            continue

                    if len(results) >= limit:
                        break

        response = {
            "query": query,
            "filters": {"region": region, "year": year, "category": category},
            "results_count": len(results),
            "results": results[:limit]
        }

        return [TextContent(
            type="text",
            text=json.dumps(response, indent=2)
        )]

    except Exception as e:
        return [TextContent(
            type="text",
            text=f"Error searching tools: {str(e)}"
        )]

async def handle_tools_statistics(args: Dict[str, Any]) -> List[TextContent]:
    """Get tools database statistics"""
    stats = {
        "total_tools": "1,725+",
        "database_tools": "1,723+",
        "installed_tools": "30+",
        "regions": {
            "USA": {"tools": "1,000+", "years": "2013-2025"},
            "Europe": {"tools": "400+", "years": "2014-2024"},
            "Asia": {"tools": "200+", "years": "2015-2024"},
            "Canada": {"tools": "100+", "years": "2023-2024"},
            "MEA": {"tools": "23", "years": "2024"}
        },
        "categories": {
            "Red Teaming": "40%",
            "Blue Team": "25%",
            "Web/AppSec": "20%",
            "Reverse Engineering": "10%",
            "OSINT": "5%"
        },
        "recent_year": "2024-2025",
        "total_categories": 5,
        "coverage_years": 13
    }

    return [TextContent(
        type="text",
        text=json.dumps(stats, indent=2)
    )]

async def handle_strategic_task(args: Dict[str, Any]) -> List[TextContent]:
    """Generate strategic task plan"""
    strategy = args["strategy"]
    target_info = args.get("target_info", {})

    strategies = {
        "static_evasion": {
            "compiler": "pluto",
            "obfuscate": True,
            "encoding": "aes",
            "entropy": 2,
            "shellcode_type": "donut",
            "description": "Focus on signature evasion using LLVM obfuscation"
        },
        "dynamic_evasion": {
            "anti_emulation": True,
            "api_unhooking": True,
            "loader": 37,
            "etw": True,
            "shellcode_type": "donut",
            "description": "Focus on behavioral evasion and anti-analysis"
        },
        "maximum_stealth": {
            "compiler": "akira",
            "obfuscate": True,
            "encoding": "aes",
            "entropy": 2,
            "anti_emulation": True,
            "api_unhooking": True,
            "loader": 77,
            "etw": True,
            "sleep": True,
            "description": "Maximum evasion combining all techniques"
        },
        "anti_forensics": {
            "self_deletion": True,
            "anti_forensic": True,
            "shellcode_type": "donut",
            "description": "Focus on post-execution trace removal"
        }
    }

    selected_strategy = strategies.get(strategy, strategies["static_evasion"])

    response = {
        "strategy": strategy,
        "target_info": target_info,
        "parameters": selected_strategy,
        "phases": [
            "1. Reconnaissance and target analysis",
            "2. Payload generation with selected strategy",
            "3. Testing in isolated environment",
            "4. Deployment with monitoring",
            "5. Post-execution cleanup (if anti-forensics enabled)"
        ]
    }

    return [TextContent(
        type="text",
        text=json.dumps(response, indent=2)
    )]

async def handle_system_health(args: Dict[str, Any]) -> List[TextContent]:
    """Get system health metrics"""
    uptime = (datetime.now() - state.start_time).total_seconds()

    health = {
        "status": "healthy",
        "uptime_seconds": round(uptime, 2),
        "total_requests": state.request_count,
        "boaz_available": BOAZ_AVAILABLE,
        "tools_database_available": os.path.exists(state.tools_db_path),
        "timestamp": datetime.now().isoformat()
    }

    return [TextContent(
        type="text",
        text=json.dumps(health, indent=2)
    )]

async def handle_reconnaissance(args: Dict[str, Any]) -> List[TextContent]:
    """Execute reconnaissance tasks"""
    target = args["target"]
    scan_type = args.get("scan_type", "quick")
    tools = args.get("tools", ["nmap"])

    # This is a placeholder - actual implementation would execute tools
    response = {
        "target": target,
        "scan_type": scan_type,
        "tools_requested": tools,
        "status": "This is a simulation. Actual tool execution requires subprocess integration.",
        "recommended_command": f"nmap -sS -T4 --top-ports 1000 {target}",
        "note": "In production, this would execute the actual tools and return results"
    }

    return [TextContent(
        type="text",
        text=json.dumps(response, indent=2)
    )]

# ============================================================================
# Utility Functions
# ============================================================================

def calculate_entropy(data: bytes) -> float:
    """Calculate Shannon entropy of data"""
    if not data:
        return 0.0

    entropy = 0.0
    byte_counts = [0] * 256

    for byte in data:
        byte_counts[byte] += 1

    data_len = len(data)
    for count in byte_counts:
        if count > 0:
            probability = count / data_len
            entropy -= probability * (probability.bit_length() - 1)

    return entropy

# ============================================================================
# Server Lifecycle
# ============================================================================

async def main():
    """Main server entry point"""
    logger.info("=" * 80)
    logger.info("HexStrike AI MCP Server Starting")
    logger.info("=" * 80)
    logger.info(f"Server: hexstrike-ai")
    logger.info(f"BOAZ Available: {BOAZ_AVAILABLE}")
    logger.info(f"Tools Database: {state.tools_db_path}")
    logger.info("=" * 80)

    # Initialize state
    state.initialize()

    # Run server
    async with stdio_server() as (read_stream, write_stream):
        logger.info("MCP Server running on stdio")
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server shutdown requested")
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)
