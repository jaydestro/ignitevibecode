#!/usr/bin/env python3
"""
Test script for Flask Todo App with Azure Cosmos DB
This script tests the basic functionality of the Cosmos DB client
"""

import os
import sys
from datetime import datetime

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from cosmos_db_client import CosmosDBClient
    from dotenv import load_dotenv
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please ensure you've installed the requirements: pip install -r requirements.txt")
    sys.exit(1)

def test_cosmos_connection():
    """Test the Cosmos DB connection and basic operations."""
    print("🧪 Testing Azure Cosmos DB Connection...")
    print("=" * 50)
    
    try:
        # Initialize client
        print("📡 Initializing Cosmos DB client...")
        client = CosmosDBClient()
        print("✅ Client initialized successfully")
        
        # Test create operation
        print("\n📝 Testing CREATE operation...")
        test_todo = client.create_todo(
            title="Test Todo Item",
            description="This is a test todo created by the test script"
        )
        print(f"✅ Created todo: {test_todo['id']}")
        
        # Test read operation
        print("\n📖 Testing READ operations...")
        all_todos = client.get_all_todos()
        print(f"✅ Retrieved {len(all_todos)} todos")
        
        # Test get by ID
        retrieved_todo = client.get_todo_by_id(test_todo['id'])
        if retrieved_todo:
            print(f"✅ Retrieved todo by ID: {retrieved_todo['title']}")
        
        # Test update operation
        print("\n✏️ Testing UPDATE operation...")
        updated_todo = client.update_todo(
            test_todo['id'],
            title="Updated Test Todo",
            description="This todo was updated by the test script",
            completed=True
        )
        if updated_todo:
            print(f"✅ Updated todo: {updated_todo['title']} (Completed: {updated_todo['completed']})")
        
        # Test filter by status
        print("\n🔍 Testing FILTER operations...")
        completed_todos = client.get_todos_by_status(completed=True)
        pending_todos = client.get_todos_by_status(completed=False)
        print(f"✅ Found {len(completed_todos)} completed todos")
        print(f"✅ Found {len(pending_todos)} pending todos")
        
        # Test delete operation
        print("\n🗑️ Testing DELETE operation...")
        deleted = client.delete_todo(test_todo['id'])
        if deleted:
            print("✅ Test todo deleted successfully")
        
        print("\n" + "=" * 50)
        print("🎉 All tests passed! Your Azure Cosmos DB setup is working correctly.")
        print("\n📋 Summary:")
        print(f"   • Database: {client.database_name}")
        print(f"   • Container: {client.container_name}")
        print(f"   • Endpoint: {client.endpoint}")
        print("   • All CRUD operations working")
        print("\n🚀 You can now run the Flask app with: python app.py")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        print("\n🔧 Troubleshooting steps:")
        print("1. Ensure Azure Cosmos DB emulator is running:")
        print("   docker ps | grep cosmos-emulator")
        print("2. Check if the emulator is accessible:")
        print("   curl -k https://localhost:8081/")
        print("3. Verify Docker container logs:")
        print("   docker logs cosmos-emulator")
        print("4. Try restarting the emulator:")
        print("   docker restart cosmos-emulator")
        return False

def check_dependencies():
    """Check if all required dependencies are installed."""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        ('flask', 'Flask'),
        ('azure.cosmos', 'azure-cosmos'),
        ('dotenv', 'python-dotenv')
    ]
    
    missing_packages = []
    
    for package, pip_name in required_packages:
        try:
            __import__(package)
            print(f"✅ {pip_name}")
        except ImportError:
            print(f"❌ {pip_name} - MISSING")
            missing_packages.append(pip_name)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please install them with:")
        print(f"pip install {' '.join(missing_packages)}")
        return False
    
    print("✅ All dependencies are installed")
    return True

def check_emulator_status():
    """Check if the Cosmos DB emulator is running."""
    print("\n🔍 Checking Azure Cosmos DB emulator status...")
    
    import subprocess
    try:
        # Check if container is running
        result = subprocess.run(
            ['docker', 'ps', '--filter', 'name=cosmos-emulator', '--format', '{{.Status}}'],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0 and result.stdout.strip():
            status = result.stdout.strip()
            if 'Up' in status:
                print(f"✅ Cosmos DB emulator is running: {status}")
                return True
            else:
                print(f"❌ Cosmos DB emulator container exists but not running: {status}")
        else:
            print("❌ Cosmos DB emulator container not found")
    except subprocess.TimeoutExpired:
        print("❌ Docker command timed out")
    except FileNotFoundError:
        print("❌ Docker not found - please ensure Docker is installed and in PATH")
    except Exception as e:
        print(f"❌ Error checking emulator status: {e}")
    
    print("\n🔧 To start the emulator, run:")
    print("   Windows: setup_emulator.bat")
    print("   macOS/Linux: ./setup_emulator.sh")
    return False

def main():
    """Main test function."""
    print("🚀 Azure Cosmos DB Flask Todo App - Test Suite")
    print("=" * 60)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check emulator status
    if not check_emulator_status():
        sys.exit(1)
    
    # Test Cosmos DB connection
    if not test_cosmos_connection():
        sys.exit(1)
    
    print("\n🎊 All systems ready! Your Flask Todo App is good to go!")

if __name__ == "__main__":
    main()
