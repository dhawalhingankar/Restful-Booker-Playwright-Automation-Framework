"""
Configuration Management for API Automation Framework
- Loads environment-specific settings from YAML
- Supports ENV variable override (e.g., ENV=qa pytest ...)
"""

import os
from pathlib import Path
import yaml
from dotenv import load_dotenv

load_dotenv()  # Load .env file if it exists

BASE_DIR = Path(__file__).parent.parent

def get_env() -> str:
    """Get the current environment from ENV variable, default to 'qa'."""
    return os.getenv("ENV", "qa").lower()

def load_environment_config(env: str = None) -> dict:
    """Load configuration for the specified environment from YAML file."""
    if env is None:
        env = get_env()
    
    config_path = BASE_DIR / "config" / "environments.yaml"
    
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found at {config_path}")
    
    with open(config_path, "r") as file:
        all_configs = yaml.safe_load(file)
    
    if env not in all_configs:
        raise ValueError(f"Environment '{env}' not found in configuration file.")
    
    return all_configs[env]

# Global config variable to be used across the framework
CONFIG = load_environment_config()
BASE_URL = CONFIG.get("base_url")
TIMEOUT = CONFIG.get("timeout", 30000)  # Default timeout of 10 seconds
DEFAULT_HEADERS = CONFIG.get("default_headers", {
    "Content-Type": "application/json",
    "Accept": "application/json"
})

AUTH_CREDENTIALS = {
    "username": os.getenv("BOOKER_USERNAME", "admin"),
    "password": os.getenv("BOOKER_PASSWORD", "password123")
}

print(f"[CONFIG] Loaded environment: {get_env()} | Base URL: {BASE_URL}")