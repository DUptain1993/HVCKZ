#!/usr/bin/env python3
"""
Gemini API Client for HexStrike AI MCP Server
Provides integration between Gemini API and MCP Server
"""

import os
import json
import logging
import asyncio
from typing import Any, Dict, List, Optional
from dataclasses import dataclass
import google.generativeai as genai

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("gemini-client")

@dataclass
class GeminiConfig:
    """Configuration for Gemini API"""
    api_key: str
    model: str = "gemini-pro"
    temperature: float = 0.7
    top_p: float = 0.95
    top_k: int = 40
    max_output_tokens: int = 8192

class GeminiMCPClient:
    """Client that integrates Gemini API with MCP Server"""

    def __init__(self, config: GeminiConfig):
        """
        Initialize Gemini MCP Client

        Args:
            config: Gemini API configuration
        """
        self.config = config
        self.model = None
        self.chat = None
        self.initialize_gemini()

    def initialize_gemini(self):
        """Initialize Gemini API"""
        try:
            genai.configure(api_key=self.config.api_key)

            # Configure generation settings
            generation_config = {
                "temperature": self.config.temperature,
                "top_p": self.config.top_p,
                "top_k": self.config.top_k,
                "max_output_tokens": self.config.max_output_tokens,
            }

            # Initialize model
            self.model = genai.GenerativeModel(
                model_name=self.config.model,
                generation_config=generation_config
            )

            logger.info(f"Gemini API initialized with model: {self.config.model}")

        except Exception as e:
            logger.error(f"Failed to initialize Gemini API: {e}")
            raise

    def start_chat(self, system_prompt: Optional[str] = None) -> None:
        """
        Start a new chat session

        Args:
            system_prompt: Optional system prompt for context
        """
        history = []

        if system_prompt:
            history.append({
                "role": "user",
                "parts": [system_prompt]
            })
            history.append({
                "role": "model",
                "parts": ["Understood. I'm ready to assist with HexStrike AI operations."]
            })

        self.chat = self.model.start_chat(history=history)
        logger.info("Chat session started")

    async def send_message(self, message: str) -> str:
        """
        Send message to Gemini and get response

        Args:
            message: User message

        Returns:
            Response from Gemini
        """
        if not self.chat:
            self.start_chat()

        try:
            response = self.chat.send_message(message)
            return response.text

        except Exception as e:
            logger.error(f"Error sending message to Gemini: {e}")
            raise

    async def send_message_with_tools(self, message: str, tools: List[Dict]) -> Dict[str, Any]:
        """
        Send message with available tools context

        Args:
            message: User message
            tools: List of available MCP tools

        Returns:
            Response with potential tool calls
        """
        # Format tools for Gemini
        tools_context = self._format_tools_for_gemini(tools)

        # Construct enhanced prompt
        enhanced_message = f"""
Available Tools:
{tools_context}

User Request:
{message}

Please analyze the request and determine if any tools should be called.
If tools are needed, respond with a JSON object containing:
{{
    "tool_calls": [
        {{
            "name": "tool_name",
            "arguments": {{...}}
        }}
    ],
    "explanation": "Why these tools are needed"
}}

If no tools are needed, respond normally.
"""

        try:
            response = await self.send_message(enhanced_message)

            # Try to parse as JSON (tool calls)
            try:
                parsed = json.loads(response)
                if "tool_calls" in parsed:
                    return {
                        "type": "tool_calls",
                        "data": parsed
                    }
            except json.JSONDecodeError:
                pass

            # Regular text response
            return {
                "type": "text",
                "data": response
            }

        except Exception as e:
            logger.error(f"Error in send_message_with_tools: {e}")
            raise

    def _format_tools_for_gemini(self, tools: List[Dict]) -> str:
        """Format tools list for Gemini understanding"""
        formatted = []

        for tool in tools:
            tool_desc = f"""
Tool: {tool['name']}
Description: {tool['description']}
Parameters: {json.dumps(tool.get('inputSchema', {}), indent=2)}
"""
            formatted.append(tool_desc)

        return "\n".join(formatted)

    async def process_tool_results(self, tool_results: List[Dict], original_message: str) -> str:
        """
        Process tool execution results with Gemini

        Args:
            tool_results: Results from MCP tool executions
            original_message: Original user message

        Returns:
            Gemini's interpretation of the results
        """
        results_context = json.dumps(tool_results, indent=2)

        follow_up_message = f"""
Original Request: {original_message}

Tool Execution Results:
{results_context}

Please analyze these results and provide a comprehensive summary for the user.
"""

        return await self.send_message(follow_up_message)

class InteractiveMCPSession:
    """Interactive session combining Gemini and MCP Server"""

    def __init__(self, gemini_client: GeminiMCPClient, mcp_tools: List[Dict]):
        """
        Initialize interactive session

        Args:
            gemini_client: Initialized Gemini client
            mcp_tools: List of available MCP tools
        """
        self.gemini = gemini_client
        self.mcp_tools = mcp_tools
        self.conversation_history = []

    async def process_user_input(self, user_input: str) -> str:
        """
        Process user input through Gemini and execute tools if needed

        Args:
            user_input: User's message

        Returns:
            Final response to user
        """
        logger.info(f"Processing user input: {user_input[:50]}...")

        # Store in history
        self.conversation_history.append({
            "role": "user",
            "content": user_input
        })

        # Get Gemini response with tools context
        response = await self.gemini.send_message_with_tools(user_input, self.mcp_tools)

        if response["type"] == "tool_calls":
            # Execute tool calls
            tool_results = await self._execute_tools(response["data"]["tool_calls"])

            # Get Gemini's interpretation of results
            final_response = await self.gemini.process_tool_results(
                tool_results,
                user_input
            )

            # Store in history
            self.conversation_history.append({
                "role": "assistant",
                "content": final_response,
                "tool_calls": response["data"]["tool_calls"],
                "tool_results": tool_results
            })

            return final_response

        else:
            # Direct text response
            self.conversation_history.append({
                "role": "assistant",
                "content": response["data"]
            })

            return response["data"]

    async def _execute_tools(self, tool_calls: List[Dict]) -> List[Dict]:
        """
        Execute MCP tool calls (placeholder - needs MCP server integration)

        Args:
            tool_calls: List of tool calls to execute

        Returns:
            List of tool execution results
        """
        results = []

        for call in tool_calls:
            tool_name = call["name"]
            tool_args = call["arguments"]

            logger.info(f"Executing tool: {tool_name}")

            # Placeholder - in production, this would call the actual MCP server
            result = {
                "tool": tool_name,
                "status": "simulated",
                "result": f"Simulated execution of {tool_name} with args: {tool_args}",
                "note": "Integrate with actual MCP server for real execution"
            }

            results.append(result)

        return results

    def get_conversation_history(self) -> List[Dict]:
        """Get conversation history"""
        return self.conversation_history

    def save_conversation(self, filepath: str):
        """Save conversation to file"""
        with open(filepath, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)

        logger.info(f"Conversation saved to {filepath}")

async def main():
    """Example usage"""
    # Load API key from environment
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        logger.error("GEMINI_API_KEY environment variable not set")
        return

    # Initialize Gemini client
    config = GeminiConfig(api_key=api_key)
    gemini_client = GeminiMCPClient(config)

    # Example MCP tools (would come from MCP server)
    mcp_tools = [
        {
            "name": "boaz_generate_payload",
            "description": "Generate evasive payload using BOAZ framework",
            "inputSchema": {"type": "object", "properties": {}}
        },
        {
            "name": "tools_search",
            "description": "Search security tools database",
            "inputSchema": {"type": "object", "properties": {}}
        }
    ]

    # Create interactive session
    session = InteractiveMCPSession(gemini_client, mcp_tools)

    # Example interaction
    user_input = "I need to generate an evasive payload for Windows 11 with maximum stealth"
    response = await session.process_user_input(user_input)

    print("Response:", response)

    # Save conversation
    session.save_conversation("conversation.json")

if __name__ == "__main__":
    asyncio.run(main())
