#!/usr/bin/env python3
"""
Production Middleware for HexStrike AI MCP Server
Includes rate limiting, error handling, logging, and monitoring
"""

import time
import logging
import functools
import asyncio
from typing import Any, Callable, Dict, Optional
from collections import defaultdict
from datetime import datetime, timedelta
import psutil

logger = logging.getLogger("hexstrike-middleware")

# ============================================================================
# Rate Limiting
# ============================================================================

class RateLimiter:
    """Token bucket rate limiter for API requests"""

    def __init__(self, requests_per_minute: int = 60, burst_size: Optional[int] = None):
        """
        Initialize rate limiter

        Args:
            requests_per_minute: Maximum requests per minute
            burst_size: Maximum burst size (default: 2x requests_per_minute)
        """
        self.requests_per_minute = requests_per_minute
        self.burst_size = burst_size or (requests_per_minute * 2)
        self.tokens = defaultdict(lambda: self.burst_size)
        self.last_update = defaultdict(lambda: time.time())
        self.rate_per_second = requests_per_minute / 60.0

    def is_allowed(self, client_id: str = "default") -> bool:
        """
        Check if request is allowed

        Args:
            client_id: Client identifier

        Returns:
            True if request is allowed
        """
        now = time.time()
        time_passed = now - self.last_update[client_id]

        # Add tokens based on time passed
        self.tokens[client_id] = min(
            self.burst_size,
            self.tokens[client_id] + time_passed * self.rate_per_second
        )

        self.last_update[client_id] = now

        if self.tokens[client_id] >= 1.0:
            self.tokens[client_id] -= 1.0
            return True

        return False

    def get_retry_after(self, client_id: str = "default") -> float:
        """
        Get time until next request is allowed

        Args:
            client_id: Client identifier

        Returns:
            Seconds until next request allowed
        """
        return (1.0 - self.tokens[client_id]) / self.rate_per_second

def rate_limit(limiter: RateLimiter, client_id: str = "default"):
    """
    Decorator for rate limiting async functions

    Args:
        limiter: RateLimiter instance
        client_id: Client identifier
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            if not limiter.is_allowed(client_id):
                retry_after = limiter.get_retry_after(client_id)
                raise RateLimitExceeded(
                    f"Rate limit exceeded. Retry after {retry_after:.2f} seconds"
                )
            return await func(*args, **kwargs)
        return wrapper
    return decorator

class RateLimitExceeded(Exception):
    """Raised when rate limit is exceeded"""
    pass

# ============================================================================
# Error Handling
# ============================================================================

class ErrorHandler:
    """Centralized error handling and logging"""

    def __init__(self):
        self.error_counts = defaultdict(int)
        self.last_error_time = defaultdict(lambda: datetime.now())

    def handle_error(self, error: Exception, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle error and return formatted response

        Args:
            error: Exception that occurred
            context: Context information (tool name, args, etc.)

        Returns:
            Formatted error response
        """
        error_type = type(error).__name__
        self.error_counts[error_type] += 1
        self.last_error_time[error_type] = datetime.now()

        logger.error(
            f"Error in {context.get('tool', 'unknown')}: {error}",
            exc_info=True,
            extra=context
        )

        return {
            "success": False,
            "error": {
                "type": error_type,
                "message": str(error),
                "context": context,
                "timestamp": datetime.now().isoformat()
            }
        }

    def get_error_stats(self) -> Dict[str, Any]:
        """Get error statistics"""
        return {
            "total_errors": sum(self.error_counts.values()),
            "errors_by_type": dict(self.error_counts),
            "last_errors": {
                error_type: time.isoformat()
                for error_type, time in self.last_error_time.items()
            }
        }

def error_handler(handler: ErrorHandler):
    """
    Decorator for error handling

    Args:
        handler: ErrorHandler instance
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except Exception as e:
                context = {
                    "function": func.__name__,
                    "args": str(args)[:100],  # Truncate for logging
                    "kwargs": str(kwargs)[:100]
                }
                return handler.handle_error(e, context)
        return wrapper
    return decorator

# ============================================================================
# Logging
# ============================================================================

class StructuredLogger:
    """Structured logging with context"""

    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.request_id = None

    def set_request_id(self, request_id: str):
        """Set request ID for context"""
        self.request_id = request_id

    def log(self, level: str, message: str, **kwargs):
        """Log with context"""
        context = {
            "request_id": self.request_id,
            "timestamp": datetime.now().isoformat(),
            **kwargs
        }

        log_func = getattr(self.logger, level.lower())
        log_func(message, extra=context)

    def info(self, message: str, **kwargs):
        self.log("INFO", message, **kwargs)

    def warning(self, message: str, **kwargs):
        self.log("WARNING", message, **kwargs)

    def error(self, message: str, **kwargs):
        self.log("ERROR", message, **kwargs)

    def debug(self, message: str, **kwargs):
        self.log("DEBUG", message, **kwargs)

# ============================================================================
# Monitoring & Metrics
# ============================================================================

class MetricsCollector:
    """Collect system and application metrics"""

    def __init__(self):
        self.request_count = 0
        self.request_times = []
        self.tool_usage = defaultdict(int)
        self.start_time = datetime.now()

    def record_request(self, tool_name: str, duration: float):
        """Record request metrics"""
        self.request_count += 1
        self.request_times.append(duration)
        self.tool_usage[tool_name] += 1

        # Keep only last 1000 request times
        if len(self.request_times) > 1000:
            self.request_times = self.request_times[-1000:]

    def get_metrics(self) -> Dict[str, Any]:
        """Get current metrics"""
        uptime = (datetime.now() - self.start_time).total_seconds()

        # System metrics
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')

        # Request metrics
        avg_response_time = (
            sum(self.request_times) / len(self.request_times)
            if self.request_times else 0
        )

        return {
            "system": {
                "cpu_percent": cpu_percent,
                "memory_percent": memory.percent,
                "memory_available_mb": memory.available / (1024 * 1024),
                "disk_percent": disk.percent,
                "disk_free_gb": disk.free / (1024 * 1024 * 1024)
            },
            "application": {
                "uptime_seconds": uptime,
                "total_requests": self.request_count,
                "requests_per_minute": (self.request_count / uptime) * 60 if uptime > 0 else 0,
                "avg_response_time_ms": avg_response_time * 1000,
                "tool_usage": dict(self.tool_usage)
            },
            "timestamp": datetime.now().isoformat()
        }

def metrics_tracker(collector: MetricsCollector):
    """
    Decorator for tracking metrics

    Args:
        collector: MetricsCollector instance
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            start_time = time.time()

            try:
                result = await func(*args, **kwargs)
                return result
            finally:
                duration = time.time() - start_time
                tool_name = kwargs.get('name', func.__name__)
                collector.record_request(tool_name, duration)

        return wrapper
    return decorator

# ============================================================================
# Input Validation
# ============================================================================

class InputValidator:
    """Validate and sanitize user inputs"""

    def __init__(self, max_length: int = 10000, blocked_paths: list = None):
        """
        Initialize validator

        Args:
            max_length: Maximum input length
            blocked_paths: List of blocked path patterns
        """
        self.max_length = max_length
        self.blocked_paths = blocked_paths or ["../", "~", "/etc", "/root"]
        self.dangerous_chars = [";", "|", "&", "$", "`", "(", ")", "<", ">"]

    def validate_string(self, value: str, field_name: str = "input") -> str:
        """
        Validate string input

        Args:
            value: Input value
            field_name: Field name for error messages

        Returns:
            Validated string

        Raises:
            ValueError: If validation fails
        """
        if not isinstance(value, str):
            raise ValueError(f"{field_name} must be a string")

        if len(value) > self.max_length:
            raise ValueError(
                f"{field_name} exceeds maximum length of {self.max_length}"
            )

        # Check for dangerous characters
        for char in self.dangerous_chars:
            if char in value:
                raise ValueError(
                    f"{field_name} contains dangerous character: {char}"
                )

        return value

    def validate_path(self, path: str, field_name: str = "path") -> str:
        """
        Validate file path

        Args:
            path: File path
            field_name: Field name for error messages

        Returns:
            Validated path

        Raises:
            ValueError: If validation fails
        """
        path = self.validate_string(path, field_name)

        # Check for blocked path patterns
        for blocked in self.blocked_paths:
            if blocked in path:
                raise ValueError(
                    f"{field_name} contains blocked pattern: {blocked}"
                )

        return path

    def validate_integer(
        self,
        value: int,
        field_name: str = "value",
        min_val: Optional[int] = None,
        max_val: Optional[int] = None
    ) -> int:
        """
        Validate integer input

        Args:
            value: Input value
            field_name: Field name for error messages
            min_val: Minimum allowed value
            max_val: Maximum allowed value

        Returns:
            Validated integer

        Raises:
            ValueError: If validation fails
        """
        if not isinstance(value, int):
            raise ValueError(f"{field_name} must be an integer")

        if min_val is not None and value < min_val:
            raise ValueError(f"{field_name} must be >= {min_val}")

        if max_val is not None and value > max_val:
            raise ValueError(f"{field_name} must be <= {max_val}")

        return value

# ============================================================================
# Request Timeout
# ============================================================================

def timeout(seconds: int):
    """
    Decorator to add timeout to async functions

    Args:
        seconds: Timeout in seconds
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await asyncio.wait_for(
                    func(*args, **kwargs),
                    timeout=seconds
                )
            except asyncio.TimeoutError:
                raise TimeoutError(
                    f"Function {func.__name__} timed out after {seconds} seconds"
                )
        return wrapper
    return decorator

# ============================================================================
# Cache
# ============================================================================

class SimpleCache:
    """Simple in-memory cache with TTL"""

    def __init__(self, ttl_seconds: int = 3600):
        """
        Initialize cache

        Args:
            ttl_seconds: Time-to-live in seconds
        """
        self.ttl_seconds = ttl_seconds
        self.cache = {}
        self.timestamps = {}

    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache

        Args:
            key: Cache key

        Returns:
            Cached value or None if not found/expired
        """
        if key not in self.cache:
            return None

        # Check if expired
        if time.time() - self.timestamps[key] > self.ttl_seconds:
            del self.cache[key]
            del self.timestamps[key]
            return None

        return self.cache[key]

    def set(self, key: str, value: Any):
        """
        Set value in cache

        Args:
            key: Cache key
            value: Value to cache
        """
        self.cache[key] = value
        self.timestamps[key] = time.time()

    def clear(self):
        """Clear all cache"""
        self.cache.clear()
        self.timestamps.clear()

    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        return {
            "size": len(self.cache),
            "ttl_seconds": self.ttl_seconds,
            "oldest_entry_age": (
                time.time() - min(self.timestamps.values())
                if self.timestamps else 0
            )
        }
