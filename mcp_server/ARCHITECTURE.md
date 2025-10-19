# HexStrike AI MCP Server - Architecture Documentation

## Overview

This document provides a comprehensive overview of the HexStrike AI MCP Server architecture, designed for production-ready integration with Google's Gemini API.

## System Architecture

### High-Level Architecture

```
┌────────────────────────────────────────────────────────────────────┐
│                         Client Layer                                │
├────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────┐       ┌──────────────────────┐            │
│  │   Gemini Client     │       │   MCP Compatible     │            │
│  │   (gemini_client.py)│       │   Clients            │            │
│  └─────────────────────┘       └──────────────────────┘            │
│            │                             │                          │
│            └─────────────┬───────────────┘                          │
│                          ▼                                          │
├────────────────────────────────────────────────────────────────────┤
│                      Protocol Layer                                 │
├────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────┐               │
│  │         MCP Server (server.py)                   │               │
│  │  • Tool Registration                             │               │
│  │  • Request Routing                               │               │
│  │  • Response Formatting                           │               │
│  └─────────────────────────────────────────────────┘               │
│                          │                                          │
│                          ▼                                          │
├────────────────────────────────────────────────────────────────────┤
│                    Middleware Layer                                 │
├────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────┐  ┌──────────┐  │
│  │Rate Limiter │  │Error Handler │  │  Logger    │  │ Validator│  │
│  │(Token Bucket)│  │(Centralized)│  │(Structured)│  │(Sanitize)│  │
│  └─────────────┘  └──────────────┘  └────────────┘  └──────────┘  │
│                                                                     │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────┐                │
│  │  Metrics    │  │    Cache     │  │  Timeout   │                │
│  │ Collector   │  │   (TTL)      │  │  Manager   │                │
│  └─────────────┘  └──────────────┘  └────────────┘                │
│                          │                                          │
│                          ▼                                          │
├────────────────────────────────────────────────────────────────────┤
│                    Business Logic Layer                             │
├────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────┐       │
│  │              Tool Handlers                               │       │
│  │                                                          │       │
│  │  • boaz_generate_payload()                              │       │
│  │  • boaz_list_loaders()                                  │       │
│  │  • boaz_list_encoders()                                 │       │
│  │  • boaz_analyze_binary()                                │       │
│  │  • tools_search()                                       │       │
│  │  • tools_get_statistics()                               │       │
│  │  • strategic_task_generate()                            │       │
│  │  • system_health()                                      │       │
│  │  • execute_reconnaissance()                             │       │
│  └─────────────────────────────────────────────────────────┘       │
│                          │                                          │
│                          ▼                                          │
├────────────────────────────────────────────────────────────────────┤
│                    Integration Layer                                │
├────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌────────────────┐   ┌────────────────┐   ┌──────────────────┐   │
│  │ BOAZ Manager   │   │ Tools Database │   │  File System     │   │
│  │ (boaz/)        │   │ (tools/)       │   │  Operations      │   │
│  └────────────────┘   └────────────────┘   └──────────────────┘   │
│                                                                     │
└────────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. MCP Server (`server.py`)

**Responsibilities:**
- Tool registration and discovery
- Request routing and dispatch
- Response formatting according to MCP protocol
- Server lifecycle management
- State management across requests

**Key Classes:**
```python
class ServerState:
    """Maintains global server state"""
    - boaz_manager: BOAZManager instance
    - tools_db_path: Path to tools database
    - request_count: Total requests processed
    - start_time: Server start timestamp

class Server:
    """Main MCP server implementation"""
    - list_tools(): Returns available tools
    - call_tool(): Routes tool execution
    - run(): Main server loop
```

**Tools Provided:**
1. `boaz_generate_payload` - BOAZ payload generation
2. `boaz_list_loaders` - List process injection loaders
3. `boaz_list_encoders` - List encoding schemes
4. `boaz_analyze_binary` - Binary entropy analysis
5. `tools_search` - Security tools database search
6. `tools_get_statistics` - Database statistics
7. `strategic_task_generate` - Strategic planning
8. `system_health` - Health monitoring
9. `execute_reconnaissance` - Tool execution

### 2. Gemini Client (`gemini_client.py`)

**Responsibilities:**
- Gemini API integration and communication
- Conversation management and history
- Tool-aware prompting
- Response processing and parsing

**Key Classes:**
```python
class GeminiConfig:
    """Configuration for Gemini API"""
    - api_key: str
    - model: str = "gemini-pro"
    - temperature: float = 0.7
    - max_output_tokens: int = 8192

class GeminiMCPClient:
    """Gemini API client with MCP integration"""
    - initialize_gemini(): Setup API client
    - start_chat(): Begin conversation
    - send_message(): Send user message
    - send_message_with_tools(): Tool-aware messaging
    - process_tool_results(): Interpret results

class InteractiveMCPSession:
    """Interactive session manager"""
    - process_user_input(): Handle user requests
    - _execute_tools(): Execute MCP tool calls
    - get_conversation_history(): Retrieve history
    - save_conversation(): Persist to file
```

### 3. Middleware Layer (`middleware.py`)

#### Rate Limiter

**Algorithm:** Token Bucket

```python
class RateLimiter:
    """Token bucket rate limiter"""
    - requests_per_minute: int
    - burst_size: int
    - tokens: Dict[str, float]
    - is_allowed(client_id): Check if request allowed
    - get_retry_after(client_id): Time until next request
```

**Configuration:**
- Default: 60 requests/minute
- Burst: 120 tokens (2x rate)
- Per-client tracking

#### Error Handler

```python
class ErrorHandler:
    """Centralized error handling"""
    - error_counts: Dict[str, int]
    - handle_error(error, context): Process error
    - get_error_stats(): Error statistics
```

**Features:**
- Error type tracking
- Contextual logging
- Formatted error responses
- Statistics collection

#### Metrics Collector

```python
class MetricsCollector:
    """System and application metrics"""
    - request_count: int
    - request_times: List[float]
    - tool_usage: Dict[str, int]
    - get_metrics(): Current metrics
```

**Metrics Tracked:**
- CPU usage (%)
- Memory usage (%)
- Disk usage (%)
- Request count
- Average response time
- Tool usage distribution

#### Input Validator

```python
class InputValidator:
    """Input validation and sanitization"""
    - validate_string(value): String validation
    - validate_path(path): Path validation
    - validate_integer(value): Integer validation
```

**Security Checks:**
- Maximum length enforcement
- Dangerous character detection
- Path traversal prevention
- Type validation

#### Cache

```python
class SimpleCache:
    """TTL-based caching"""
    - ttl_seconds: int
    - get(key): Retrieve cached value
    - set(key, value): Store value
    - clear(): Clear all cache
```

**Features:**
- Time-to-live (default 3600s)
- Automatic expiration
- Statistics tracking

## Data Flow

### Request Processing Flow

```
1. Client Request
   ↓
2. MCP Protocol Parsing
   ↓
3. Middleware Processing
   │
   ├─→ Rate Limit Check
   │   (Token bucket algorithm)
   │
   ├─→ Input Validation
   │   (Sanitize and validate)
   │
   ├─→ Request Logging
   │   (Structured logging)
   │
   └─→ Metrics Recording
       (Start timer)
   ↓
4. Tool Handler Dispatch
   │
   ├─→ boaz_generate_payload
   │   ├─→ Validate config
   │   ├─→ Call BOAZ Manager
   │   └─→ Return result
   │
   ├─→ tools_search
   │   ├─→ Cache check
   │   ├─→ Database query
   │   └─→ Cache result
   │
   └─→ Other handlers...
   ↓
5. Response Formatting
   ↓
6. Middleware Post-Processing
   │
   ├─→ Metrics Recording
   │   (Stop timer, update counters)
   │
   ├─→ Response Logging
   │
   └─→ Error Handling
       (If error occurred)
   ↓
7. MCP Protocol Response
   ↓
8. Client Receives Response
```

### Error Handling Flow

```
Error Occurs
   ↓
Error Handler.handle_error()
   ↓
1. Increment error counter
2. Log error with context
3. Format error response
   ↓
Return formatted error to client
```

## Configuration Management

### Configuration Sources (Priority Order)

1. **Environment Variables** (highest priority)
2. **config.yaml** file
3. **Default values** (lowest priority)

### Configuration Loading

```python
# Environment variables override config file
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or config["gemini"]["api_key"]
LOG_LEVEL = os.getenv("LOG_LEVEL") or config["server"]["log_level"]
```

## State Management

### Server State

```python
class ServerState:
    def __init__(self):
        self.boaz_manager = None  # Initialized on first use
        self.tools_db_path = "/home/MrFkry/Agent/tools"
        self.request_count = 0
        self.start_time = datetime.now()
```

**State Lifecycle:**
1. Initialization: Server startup
2. Persistence: In-memory during server runtime
3. Cleanup: Graceful shutdown

## Security Architecture

### Security Layers

```
┌────────────────────────────────────────┐
│         Input Validation               │
│  • Length limits                       │
│  • Character filtering                 │
│  • Path traversal prevention           │
└────────────────────────────────────────┘
           ↓
┌────────────────────────────────────────┐
│         Rate Limiting                  │
│  • Token bucket algorithm              │
│  • Per-client tracking                 │
│  • Burst protection                    │
└────────────────────────────────────────┘
           ↓
┌────────────────────────────────────────┐
│         Access Control                 │
│  • API key validation                  │
│  • Request authentication              │
│  • Resource authorization              │
└────────────────────────────────────────┘
           ↓
┌────────────────────────────────────────┐
│         Audit Logging                  │
│  • All requests logged                 │
│  • Error tracking                      │
│  • Security events                     │
└────────────────────────────────────────┘
```

### Security Best Practices Implemented

1. **Principle of Least Privilege**
   - Non-root user in Docker
   - Read-only mounts for data
   - Restricted file system access

2. **Defense in Depth**
   - Multiple validation layers
   - Rate limiting + input validation
   - Error handling + logging

3. **Secure by Default**
   - Rate limiting enabled
   - Input validation on
   - Comprehensive logging

## Performance Optimization

### Caching Strategy

```
Request
   ↓
Cache Check
   │
   ├─→ Cache Hit ──→ Return cached result
   │
   └─→ Cache Miss
       ↓
       Execute tool
       ↓
       Store in cache (TTL: 3600s)
       ↓
       Return result
```

### Async Operations

All tool handlers are async:
```python
async def handle_boaz_generate_payload(args: Dict[str, Any]) -> List[TextContent]:
    # Async execution allows concurrent requests
    pass
```

### Resource Management

- Worker threads: 4 (configurable)
- Max concurrent requests: 10
- Request timeout: 120 seconds
- Cache size limit: 500 MB

## Monitoring and Observability

### Metrics Architecture

```
Application
   ↓
MetricsCollector
   ↓
Prometheus Client
   ↓
Prometheus Server
   ↓
Grafana Dashboard
```

### Key Metrics

**System Metrics:**
- `hexstrike_cpu_percent`
- `hexstrike_memory_percent`
- `hexstrike_disk_percent`

**Application Metrics:**
- `hexstrike_requests_total`
- `hexstrike_request_duration_seconds`
- `hexstrike_tool_usage_total`
- `hexstrike_errors_total`
- `hexstrike_cache_hits_total`

### Logging Strategy

**Log Levels:**
- `DEBUG`: Detailed diagnostic information
- `INFO`: General informational messages
- `WARNING`: Warning messages
- `ERROR`: Error messages with stack traces

**Log Destinations:**
- Console (stdout): INFO and above
- File (server.log): All levels
- Structured logging with request context

## Deployment Architecture

### Local Deployment

```
Python Virtual Environment
   ├── Python 3.8+
   ├── MCP Server
   ├── Dependencies
   └── Configuration
```

### Docker Deployment

```
Docker Container
   ├── Python 3.11-slim
   ├── MCP Server
   ├── Volume Mounts
   │   ├── /app/logs
   │   ├── /app/cache
   │   ├── /BOAZ_beta (read-only)
   │   └── /tools (read-only)
   └── Network Bridge
```

### Docker Compose Deployment

```
Docker Compose Stack
   ├── mcp-server
   ├── redis (caching)
   ├── prometheus (metrics)
   └── grafana (visualization)
```

## Scalability Considerations

### Horizontal Scaling

- Stateless design allows multiple instances
- Redis for shared caching (optional)
- Load balancer for request distribution

### Vertical Scaling

- Increase worker threads
- Increase cache size
- Allocate more memory/CPU

### Bottlenecks

1. **BOAZ Payload Generation**: CPU-intensive
   - Mitigation: Queue-based processing
   - Separate worker pool

2. **Tools Database Search**: I/O-intensive
   - Mitigation: Aggressive caching
   - Elasticsearch integration (future)

3. **Gemini API**: Rate-limited by provider
   - Mitigation: Local rate limiting
   - Request queuing

## Future Enhancements

1. **Distributed Caching**: Redis cluster
2. **Database Integration**: PostgreSQL for persistence
3. **Message Queue**: RabbitMQ for async processing
4. **API Gateway**: Kong or similar
5. **Service Mesh**: Istio for advanced networking
6. **Auto-scaling**: Kubernetes HPA

---

**Document Version**: 1.0.0
**Last Updated**: 2025-10-19
**Author**: HexStrike AI Team
