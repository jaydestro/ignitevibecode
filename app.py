import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from cosmos_db_client import CosmosDBClient
import config  # Import our configuration module

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.urandom(24)  # For flash messages

# Initialize Cosmos DB client
try:
    cosmos_client = CosmosDBClient()
    print("Successfully initialized Cosmos DB client")
except Exception as e:
    print(f"Failed to initialize Cosmos DB client: {e}")
    cosmos_client = None

@app.route('/')
def index():
    """Display the main todo list page."""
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
    """Add a new todo item."""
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
    """Toggle the completion status of a todo item."""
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
    """Delete a todo item."""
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
    """Edit a todo item."""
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

# API endpoints for potential future use
@app.route('/api/todos', methods=['GET'])
def api_get_todos():
    """API endpoint to get all todos."""
    if not cosmos_client:
        return jsonify({'error': 'Database connection error'}), 500
    
    try:
        todos = cosmos_client.get_all_todos()
        return jsonify({'todos': todos})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos', methods=['POST'])
def api_create_todo():
    """API endpoint to create a new todo."""
    if not cosmos_client:
        return jsonify({'error': 'Database connection error'}), 500
    
    data = request.get_json()
    if not data or not data.get('title'):
        return jsonify({'error': 'Title is required'}), 400
    
    try:
        todo = cosmos_client.create_todo(
            data['title'], 
            data.get('description', '')
        )
        return jsonify({'todo': todo}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos/<todo_id>', methods=['PUT'])
def api_update_todo(todo_id):
    """API endpoint to update a todo."""
    if not cosmos_client:
        return jsonify({'error': 'Database connection error'}), 500
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        todo = cosmos_client.update_todo(
            todo_id,
            title=data.get('title'),
            description=data.get('description'),
            completed=data.get('completed')
        )
        if todo:
            return jsonify({'todo': todo})
        else:
            return jsonify({'error': 'Todo not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos/<todo_id>', methods=['DELETE'])
def api_delete_todo(todo_id):
    """API endpoint to delete a todo."""
    if not cosmos_client:
        return jsonify({'error': 'Database connection error'}), 500
    
    try:
        if cosmos_client.delete_todo(todo_id):
            return jsonify({'message': 'Todo deleted successfully'})
        else:
            return jsonify({'error': 'Todo not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Check if running in development mode
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    print("Starting Flask Todo App...")
    print("Make sure your Azure Cosmos DB emulator is running on localhost:8081")
    print("To start the emulator, run:")
    print("docker run --detach --publish 8081:8081 --publish 1234:1234 mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview --protocol https")
    
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
