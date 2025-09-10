"""
Configuration module for Flask Todo App with Azure Cosmos DB
Handles SSL warnings and environment setup
"""

import os
import warnings
import urllib3
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def configure_ssl_warnings():
    """
    Configure SSL warnings for local development with Azure Cosmos DB emulator.
    
    The Azure Cosmos DB emulator uses self-signed certificates which generate
    SSL warnings. This is expected behavior for local development.
    """
    # Disable urllib3 InsecureRequestWarning
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    # Suppress specific SSL warnings
    warnings.filterwarnings(
        "ignore", 
        message="Unverified HTTPS request is being made to host 'localhost'"
    )
    warnings.filterwarnings(
        "ignore", 
        message="Unverified HTTPS request is being made to host '127.0.0.1'"
    )
    warnings.filterwarnings(
        "ignore", 
        category=urllib3.exceptions.InsecureRequestWarning
    )

def get_config():
    """Get application configuration from environment variables."""
    return {
        'COSMOS_ENDPOINT': os.getenv('COSMOS_ENDPOINT', 'https://localhost:8081'),
        'COSMOS_KEY': os.getenv('COSMOS_KEY'),
        'DATABASE_NAME': os.getenv('DATABASE_NAME', 'TodoApp'),
        'CONTAINER_NAME': os.getenv('CONTAINER_NAME', 'todos'),
        'FLASK_DEBUG': os.getenv('FLASK_DEBUG', 'True').lower() == 'true',
        'FLASK_HOST': os.getenv('FLASK_HOST', '0.0.0.0'),
        'FLASK_PORT': int(os.getenv('FLASK_PORT', 5000))
    }

# Configure SSL warnings when module is imported
configure_ssl_warnings()

print("✅ SSL warnings configured for local development")
