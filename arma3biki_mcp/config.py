"""Configuration for Arma 3 SQF MCP Server."""

from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent

# Database path
DB_PATH = PROJECT_ROOT.parent / "arma3_parser" / "data" / "arma3_commands.db"

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = PROJECT_ROOT / "logs" / "mcp_server.log"

# Server settings
MCP_SERVER_NAME = "arma3-sqf-mcp"
MCP_SERVER_VERSION = "1.0.0"

# Create log directory
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
