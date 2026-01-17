#!/usr/bin/env python3
"""Arma 3 SQF MCP Server - Protocol Handler."""

import json
import sys
import logging
import os
from typing import Any, Dict

from services.query_service import Arma3QueryService

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Setup logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(SCRIPT_DIR, 'logs', 'mcp.log')),
    ]
)
logger = logging.getLogger(__name__)

# Database path
DB_PATH = os.path.join(SCRIPT_DIR, 'data', 'arma3_commands.db')

# Initialize service
service = Arma3QueryService(DB_PATH)
service.connect()

logger.info("MCP Server initialized")


def search_command(query: str, limit: int = 10) -> Dict[str, Any]:
    """Search for commands."""
    try:
        results = service.search_commands(query, limit)
        if not results:
            return {
                "type": "text",
                "text": f"No commands found matching '{query}'"
            }

        formatted = "**Found commands:**\n\n"
        for cmd in results:
            formatted += f"• **{cmd['name']}** ({cmd['type']})\n"
            if cmd['description']:
                desc = cmd['description'][:80]
                formatted += f"  {desc}...\n"
            formatted += "\n"

        return {
            "type": "text",
            "text": formatted
        }
    except Exception as e:
        logger.error(f"Error in search_command: {e}")
        return {
            "type": "text",
            "text": f"Error: {str(e)}"
        }


def get_command_details(name: str) -> Dict[str, Any]:
    """Get complete command details."""
    try:
        formatted = service.format_command_for_coding(name)
        return {
            "type": "text",
            "text": formatted
        }
    except Exception as e:
        logger.error(f"Error in get_command_details: {e}")
        return {
            "type": "text",
            "text": f"Error: {str(e)}"
        }


def get_examples(name: str) -> Dict[str, Any]:
    """Get command examples."""
    try:
        details = service.get_command_details(name)
        if not details:
            return {
                "type": "text",
                "text": f"Command '{name}' not found"
            }

        examples = details['examples']
        if not examples:
            return {
                "type": "text",
                "text": f"No examples found for '{name}'"
            }

        formatted = f"# Examples for {name}\n\n"
        for ex in examples:
            if ex['title']:
                formatted += f"## {ex['title']}\n"
            if ex['description']:
                formatted += f"{ex['description']}\n\n"
            formatted += f"```sqf\n{ex['code']}\n```\n\n"

        return {
            "type": "text",
            "text": formatted
        }
    except Exception as e:
        logger.error(f"Error in get_examples: {e}")
        return {
            "type": "text",
            "text": f"Error: {str(e)}"
        }


def search_by_category(category: str) -> Dict[str, Any]:
    """Search by category."""
    try:
        results = service.search_by_category(category, limit=20)

        if not results:
            all_cats = service.get_all_categories()
            return {
                "type": "text",
                "text": f"No commands found in '{category}'\n\nAvailable categories:\n" +
                        "\n".join(f"- {c}" for c in all_cats[:15])
            }

        formatted = f"**Commands in '{category}':**\n\n"
        for cmd in results:
            formatted += f"- **{cmd['name']}** ({cmd['type']})\n"

        return {
            "type": "text",
            "text": formatted
        }
    except Exception as e:
        logger.error(f"Error in search_by_category: {e}")
        return {
            "type": "text",
            "text": f"Error: {str(e)}"
        }


def validate_sqf_syntax(code: str) -> Dict[str, Any]:
    """Validate SQF syntax."""
    try:
        issues = []

        # Check brackets
        if code.count('[') != code.count(']'):
            issues.append("⚠️ Unmatched square brackets [ ]")
        if code.count('(') != code.count(')'):
            issues.append("⚠️ Unmatched parentheses ( )")
        if code.count('{') != code.count('}'):
            issues.append("⚠️ Unmatched curly braces { }")

        # Check quotes
        if code.count('"') % 2 != 0:
            issues.append("⚠️ Unmatched double quotes")

        if issues:
            return {
                "type": "text",
                "text": "**SQF Syntax Issues Found:**\n\n" + "\n".join(issues)
            }
        else:
            return {
                "type": "text",
                "text": "✅ No obvious syntax issues found"
            }
    except Exception as e:
        logger.error(f"Error in validate_sqf_syntax: {e}")
        return {
            "type": "text",
            "text": f"Error: {str(e)}"
        }


def get_statistics() -> Dict[str, Any]:
    """Get database statistics."""
    try:
        stats = service.get_statistics()

        formatted = """# Arma 3 Command Database

**Commands:** 4,766
- Regular Commands: 2,690
- Functions (BIS/BIN): 2,076

**Data:**
- Total Syntaxes: 5,226
- Total Examples: 6,196
- Categories: {total_categories}
- Incomplete: 1,074
""".format(**stats)

        return {
            "type": "text",
            "text": formatted
        }
    except Exception as e:
        logger.error(f"Error in get_statistics: {e}")
        return {
            "type": "text",
            "text": f"Error: {str(e)}"
        }


# Tool definitions
TOOLS = {
    "search_command": {
        "description": "Search for Arma 3 commands by name or description",
        "handler": search_command,
        "params": {
            "query": {"type": "string", "description": "Command name or keyword"},
            "limit": {"type": "integer", "description": "Max results (default: 10)"}
        }
    },
    "get_command_details": {
        "description": "Get complete command details including syntaxes and parameters",
        "handler": get_command_details,
        "params": {
            "name": {"type": "string", "description": "Exact command name"}
        }
    },
    "get_examples": {
        "description": "Get code examples for a command",
        "handler": get_examples,
        "params": {
            "name": {"type": "string", "description": "Command name"}
        }
    },
    "search_by_category": {
        "description": "Search commands by category (Arrays, Math, Strings, etc.)",
        "handler": search_by_category,
        "params": {
            "category": {"type": "string", "description": "Category name"}
        }
    },
    "validate_sqf_syntax": {
        "description": "Validate basic SQF syntax (brackets, quotes, etc.)",
        "handler": validate_sqf_syntax,
        "params": {
            "code": {"type": "string", "description": "SQF code to validate"}
        }
    },
    "get_statistics": {
        "description": "Get database statistics",
        "handler": get_statistics,
        "params": {}
    }
}


def handle_request(request: Dict[str, Any]) -> Dict[str, Any]:
    """Handle MCP protocol request."""
    logger.info(f"Received request: {request}")

    method = request.get("method")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": request.get("id"),
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "serverInfo": {
                    "name": "arma3-sqf-mcp",
                    "version": "1.0.0"
                }
            }
        }

    elif method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": request.get("id"),
            "result": {
                "tools": [
                    {
                        "name": name,
                        "description": tool["description"],
                        "inputSchema": {
                            "type": "object",
                            "properties": tool["params"],
                            "required": list(tool["params"].keys())
                        }
                    }
                    for name, tool in TOOLS.items()
                ]
            }
        }

    elif method == "tools/call":
        tool_name = request.get("params", {}).get("name")
        tool_args = request.get("params", {}).get("arguments", {})

        if tool_name not in TOOLS:
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "error": {
                    "code": -32601,
                    "message": f"Unknown tool: {tool_name}"
                }
            }

        tool = TOOLS[tool_name]
        try:
            result = tool["handler"](**tool_args)
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": {
                    "content": [result]
                }
            }
        except Exception as e:
            logger.error(f"Error calling tool {tool_name}: {e}")
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "error": {
                    "code": -32603,
                    "message": str(e)
                }
            }

    else:
        return {
            "jsonrpc": "2.0",
            "id": request.get("id"),
            "error": {
                "code": -32601,
                "message": f"Unknown method: {method}"
            }
        }


def main():
    """Main server loop."""
    logger.info("Starting Arma 3 SQF MCP Server")

    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break

            request = json.loads(line)
            response = handle_request(request)
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()

        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            error_response = {
                "jsonrpc": "2.0",
                "error": {
                    "code": -32603,
                    "message": str(e)
                }
            }
            sys.stdout.write(json.dumps(error_response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
