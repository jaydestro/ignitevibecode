# Flask Todo App Blueprint - Exact Recreation Guide

## Quick Start Commands
```bash
# 1. Create project structure
mkdir flask-todo-cosmos && cd flask-todo-cosmos

# 2. Create requirements.txt
echo "Flask==3.0.0
azure-cosmos==4.5.1
python-dotenv==1.0.0
Werkzeug==3.0.1
urllib3>=1.26.0
requests>=2.28.0" > requirements.txt

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start emulator
docker run --detach --name cosmos-emulator --publish 8081:8081 --publish 1234:1234 mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview --protocol https

# 5. Create files using templates below
# 6. Run application
python run.py
```

## File Templates

### .env
```env
COSMOS_ENDPOINT=https://localhost:8081
COSMOS_KEY=C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw==
DATABASE_NAME=TodoApp
CONTAINER_NAME=todos
FLASK_ENV=development
FLASK_DEBUG=True
```

### config.py
```python
import os
import warnings
import urllib3
from dotenv import load_dotenv

load_dotenv()

def configure_ssl_warnings():
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made to host 'localhost'")
    warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made to host '127.0.0.1'")
    warnings.filterwarnings("ignore", category=urllib3.exceptions.InsecureRequestWarning)

def get_config():
    return {
        'COSMOS_ENDPOINT': os.getenv('COSMOS_ENDPOINT', 'https://localhost:8081'),
        'COSMOS_KEY': os.getenv('COSMOS_KEY'),
        'DATABASE_NAME': os.getenv('DATABASE_NAME', 'TodoApp'),
        'CONTAINER_NAME': os.getenv('CONTAINER_NAME', 'todos'),
        'FLASK_DEBUG': os.getenv('FLASK_DEBUG', 'True').lower() == 'true',
        'FLASK_HOST': os.getenv('FLASK_HOST', '0.0.0.0'),
        'FLASK_PORT': int(os.getenv('FLASK_PORT', 5000))
    }

configure_ssl_warnings()
print("✅ SSL warnings configured for local development")
```

### cosmos_db_client.py
```python
import os
from datetime import datetime
from typing import List, Optional
from azure.cosmos import CosmosClient, PartitionKey, exceptions
import config

class CosmosDBClient:
    def __init__(self):
        self.endpoint = os.getenv('COSMOS_ENDPOINT', 'https://localhost:8081')
        self.key = os.getenv('COSMOS_KEY')
        self.database_name = os.getenv('DATABASE_NAME', 'TodoApp')
        self.container_name = os.getenv('CONTAINER_NAME', 'todos')
        
        self.client = CosmosClient(
            self.endpoint,
            self.key,
            connection_verify=False,
            consistency_level='Session'
        )
        
        self._init_database_and_container()
    
    def _init_database_and_container(self):
        try:
            self.database = self.client.create_database_if_not_exists(id=self.database_name)
            self.container = self.database.create_container_if_not_exists(
                id=self.container_name,
                partition_key=PartitionKey(path="/id"),
                offer_throughput=400
            )
            print(f"✅ Connected to Cosmos DB: {self.database_name}/{self.container_name}")
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error initializing database/container: {e}")
            raise
    
    def create_todo(self, title: str, description: str = "") -> dict:
        try:
            todo_item = {
                'id': f"todo_{datetime.utcnow().isoformat()}_{hash(title) % 10000}",
                'title': title,
                'description': description,
                'completed': False,
                'created_at': datetime.utcnow().isoformat(),
                'updated_at': datetime.utcnow().isoformat()
            }
            created_item = self.container.create_item(body=todo_item)
            return created_item
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error creating todo: {e}")
            raise
    
    def get_all_todos(self) -> List[dict]:
        try:
            query = "SELECT * FROM c ORDER BY c.created_at DESC"
            items = list(self.container.query_items(query=query, enable_cross_partition_query=True))
            return items
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error retrieving todos: {e}")
            return []
    
    def get_todo_by_id(self, todo_id: str) -> Optional[dict]:
        try:
            item = self.container.read_item(item=todo_id, partition_key=todo_id)
            return item
        except exceptions.CosmosResourceNotFoundError:
            return None
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error retrieving todo {todo_id}: {e}")
            return None
    
    def update_todo(self, todo_id: str, title: Optional[str] = None, 
                   description: Optional[str] = None, 
                   completed: Optional[bool] = None) -> Optional[dict]:
        try:
            existing_item = self.get_todo_by_id(todo_id)
            if not existing_item:
                return None
            
            if title is not None:
                existing_item['title'] = title
            if description is not None:
                existing_item['description'] = description
            if completed is not None:
                existing_item['completed'] = completed
            
            existing_item['updated_at'] = datetime.utcnow().isoformat()
            
            updated_item = self.container.replace_item(item=existing_item, body=existing_item)
            return updated_item
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error updating todo {todo_id}: {e}")
            return None
    
    def delete_todo(self, todo_id: str) -> bool:
        try:
            self.container.delete_item(item=todo_id, partition_key=todo_id)
            return True
        except exceptions.CosmosResourceNotFoundError:
            return False
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error deleting todo {todo_id}: {e}")
            return False
    
    def get_todos_by_status(self, completed: bool) -> List[dict]:
        try:
            query = "SELECT * FROM c WHERE c.completed = @completed ORDER BY c.created_at DESC"
            items = list(self.container.query_items(
                query=query,
                parameters=[{"name": "@completed", "value": completed}],
                enable_cross_partition_query=True
            ))
            return items
        except exceptions.CosmosHttpResponseError as e:
            print(f"❌ Error retrieving todos by status: {e}")
            return []
```

### app.py
```python
import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from cosmos_db_client import CosmosDBClient
import config

app = Flask(__name__)
app.secret_key = os.urandom(24)

try:
    cosmos_client = CosmosDBClient()
    print("✅ Cosmos DB client initialized")
except Exception as e:
    print(f"❌ Failed to initialize Cosmos DB client: {e}")
    cosmos_client = None

@app.route('/')
def index():
    if not cosmos_client:
        flash('Database connection error. Please check your Cosmos DB emulator.', 'error')
        return render_template('index.html', todos=[])
    
    try:
        todos = cosmos_client.get_all_todos()
        return render_template('index.html', todos=todos)
    except Exception as e:
        flash(f'Error retrieving todos: {str(e)}', 'error')
        return render_template('index.html', todos=[])

@app.route('/add', methods=['POST'])
def add_todo():
    if not cosmos_client:
        flash('Database connection error.', 'error')
        return redirect(url_for('index'))
    
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    
    if not title:
        flash('Title is required.', 'error')
        return redirect(url_for('index'))
    
    try:
        cosmos_client.create_todo(title, description)
        flash('Todo added successfully!', 'success')
    except Exception as e:
        flash(f'Error adding todo: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/toggle/<todo_id>')
def toggle_todo(todo_id):
    if not cosmos_client:
        flash('Database connection error.', 'error')
        return redirect(url_for('index'))
    
    try:
        todo = cosmos_client.get_todo_by_id(todo_id)
        if todo:
            cosmos_client.update_todo(todo_id, completed=not todo['completed'])
            flash('Todo updated successfully!', 'success')
        else:
            flash('Todo not found.', 'error')
    except Exception as e:
        flash(f'Error updating todo: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/delete/<todo_id>')
def delete_todo(todo_id):
    if not cosmos_client:
        flash('Database connection error.', 'error')
        return redirect(url_for('index'))
    
    try:
        if cosmos_client.delete_todo(todo_id):
            flash('Todo deleted successfully!', 'success')
        else:
            flash('Todo not found.', 'error')
    except Exception as e:
        flash(f'Error deleting todo: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/edit/<todo_id>', methods=['GET', 'POST'])
def edit_todo(todo_id):
    if not cosmos_client:
        flash('Database connection error.', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'GET':
        try:
            todo = cosmos_client.get_todo_by_id(todo_id)
            if todo:
                return render_template('edit.html', todo=todo)
            else:
                flash('Todo not found.', 'error')
                return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error retrieving todo: {str(e)}', 'error')
            return redirect(url_for('index'))
    
    elif request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        
        if not title:
            flash('Title is required.', 'error')
            return redirect(url_for('edit_todo', todo_id=todo_id))
        
        try:
            cosmos_client.update_todo(todo_id, title=title, description=description)
            flash('Todo updated successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error updating todo: {str(e)}', 'error')
            return redirect(url_for('edit_todo', todo_id=todo_id))

# REST API Endpoints
@app.route('/api/todos', methods=['GET'])
def api_get_todos():
    if not cosmos_client:
        return jsonify({'error': 'Database connection error'}), 500
    
    try:
        todos = cosmos_client.get_all_todos()
        return jsonify({'todos': todos})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos', methods=['POST'])
def api_create_todo():
    if not cosmos_client:
        return jsonify({'error': 'Database connection error'}), 500
    
    data = request.get_json()
    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    
    try:
        todo = cosmos_client.create_todo(data['title'], data.get('description', ''))
        return jsonify({'todo': todo}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
```

### run.py
```python
#!/usr/bin/env python3
import os
import sys
import warnings
import urllib3
from dotenv import load_dotenv

load_dotenv()

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
warnings.filterwarnings("ignore", message="Unverified HTTPS request")
warnings.filterwarnings("ignore", category=urllib3.exceptions.InsecureRequestWarning)

def check_emulator_connection():
    import requests
    
    try:
        endpoint = os.getenv('COSMOS_ENDPOINT', 'https://localhost:8081')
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
    print("🚀 Starting Flask Todo App with Azure Cosmos DB...")
    print("=" * 50)
    
    if not check_emulator_connection():
        print("\n🔧 Troubleshooting:")
        print("1. Run: docker ps | grep cosmos-emulator")
        print("2. If not running: ./setup_emulator.bat (Windows) or ./setup_emulator.sh (Unix)")
        print("3. Wait for emulator to fully start (30-60 seconds)")
        sys.exit(1)
    
    print("✅ Azure Cosmos DB emulator connection verified")
    
    try:
        from app import app
        print("✅ Flask app loaded successfully")
        print("\n🌐 Starting Flask development server...")
        print("📱 Open your browser to: http://localhost:5000")
        print("🔍 Data Explorer available at: http://localhost:1234")
        print("\n⏹️  Press CTRL+C to stop the server")
        print("=" * 50)
        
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
```

## Bootstrap Templates

Use Bootstrap 5 with cosmos gradient theme:
- Header: `background: linear-gradient(135deg, #667eea 0%, #764ba2 100%)`
- Responsive cards for todos
- Flash message system
- Action buttons with icons
- Statistics dashboard

## Emulator Setup

### Windows (setup_emulator.bat)
```batch
@echo off
echo === Azure Cosmos DB Emulator Setup ===
docker pull mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview
docker stop cosmos-emulator 2>nul
docker rm cosmos-emulator 2>nul
docker run -d --name cosmos-emulator --publish 8081:8081 --publish 1234:1234 mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview --protocol https
echo ✅ Emulator started - API: https://localhost:8081, Explorer: http://localhost:1234
```

### Unix (setup_emulator.sh)
```bash
#!/bin/bash
echo "=== Azure Cosmos DB Emulator Setup ==="
docker pull mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview
docker stop cosmos-emulator 2>/dev/null || true
docker rm cosmos-emulator 2>/dev/null || true
docker run -d --name cosmos-emulator --publish 8081:8081 --publish 1234:1234 mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview --protocol https
echo "✅ Emulator started - API: https://localhost:8081, Explorer: http://localhost:1234"
```

This blueprint provides exact templates for recreating the Flask Todo app with Azure Cosmos DB integration, including SSL warning suppression, proper error handling, and professional UI design.
