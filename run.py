#!/usr/bin/env python3
"""
Startup script for Flask Todo App with Azure Cosmos DB
This script provides better error handling and startup checks
"""

import os
import sys
import warnings
import urllib3
from dotenv import load_dotenv

# Load environment variables first
load_dotenv()

# Suppress SSL warnings for local emulator (development only)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
warnings.filterwarnings("ignore", message="Unverified HTTPS request")
warnings.filterwarnings("ignore", category=urllib3.exceptions.InsecureRequestWarning)

def check_emulator_connection():
    """Check if the Cosmos DB emulator is running and accessible."""
    import requests
    
    try:
        endpoint = os.getenv('COSMOS_ENDPOINT', 'https://localhost:8081')
        # Try to connect to the emulator
        response = requests.get(endpoint, verify=False, timeout=5)
        return True
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Azure Cosmos DB emulator")
        print("Please ensure the emulator is running:")
        print("   Windows: setup_emulator.bat")
        print("   macOS/Linux: ./setup_emulator.sh")
        return False
    except Exception as e:
        print(f"❌ Error connecting to emulator: {e}")
        return False

def main():
    """Main startup function."""
    print("🚀 Starting Flask Todo App with Azure Cosmos DB...")
    print("=" * 50)
    
    # Check if emulator is running
    if not check_emulator_connection():
        print("\n🔧 Troubleshooting:")
        print("1. Run: docker ps | grep cosmos-emulator")
        print("2. If not running: ./setup_emulator.bat (Windows) or ./setup_emulator.sh (Unix)")
        print("3. Wait for emulator to fully start (30-60 seconds)")
        sys.exit(1)
    
    print("✅ Azure Cosmos DB emulator connection verified")
    
    # Import and run the Flask app
    try:
        from app import app
        print("✅ Flask app loaded successfully")
        print("\n🌐 Starting Flask development server...")
        print("📱 Open your browser to: http://localhost:5000")
        print("🔍 Data Explorer available at: http://localhost:1234")
        print("\n⏹️  Press CTRL+C to stop the server")
        print("=" * 50)
        
        # Run the Flask app
        debug_mode = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
        app.run(debug=debug_mode, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"❌ Failed to import Flask app: {e}")
        print("Please ensure all dependencies are installed:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Flask app stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Failed to start Flask app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
