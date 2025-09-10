import os
from datetime import datetime
from typing import List, Optional
from azure.cosmos import CosmosClient, PartitionKey, exceptions
import config  # Import our configuration module

class CosmosDBClient:
    """
    Azure Cosmos DB client for managing todo items.
    
    This client handles connection to Azure Cosmos DB using the local vnext preview emulator
    and provides methods for CRUD operations on todo items.
    """
    
    def __init__(self):
        """Initialize the Cosmos DB client with emulator settings."""
        self.endpoint = os.getenv('COSMOS_ENDPOINT', 'https://localhost:8081')
        self.key = os.getenv('COSMOS_KEY')
        self.database_name = os.getenv('DATABASE_NAME', 'TodoApp')
        self.container_name = os.getenv('CONTAINER_NAME', 'todos')
        
        # Initialize client with SSL verification disabled for local emulator
        self.client = CosmosClient(
            self.endpoint,
            self.key,
            connection_verify=False,  # Required for local emulator
            consistency_level='Session'  # Default consistency level
        )
        
        # Initialize database and container
        self._init_database_and_container()
    
    def _init_database_and_container(self):
        """Initialize database and container if they don't exist."""
        try:
            # Create database if it doesn't exist
            self.database = self.client.create_database_if_not_exists(
                id=self.database_name
            )
            
            # Create container if it doesn't exist with partition key
            self.container = self.database.create_container_if_not_exists(
                id=self.container_name,
                partition_key=PartitionKey(path="/id"),
                offer_throughput=400
            )
            
            print(f"Successfully connected to Cosmos DB: {self.database_name}/{self.container_name}")
            
        except exceptions.CosmosHttpResponseError as e:
            print(f"Error initializing database/container: {e}")
            raise
    
    def create_todo(self, title: str, description: str = "") -> dict:
        """
        Create a new todo item.
        
        Args:
            title (str): The title of the todo item
            description (str): Optional description of the todo item
            
        Returns:
            dict: The created todo item
        """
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
            print(f"Error creating todo: {e}")
            raise
    
    def get_all_todos(self) -> List[dict]:
        """
        Retrieve all todo items.
        
        Returns:
            List[dict]: List of all todo items
        """
        try:
            query = "SELECT * FROM c ORDER BY c.created_at DESC"
            items = list(self.container.query_items(
                query=query,
                enable_cross_partition_query=True
            ))
            return items
            
        except exceptions.CosmosHttpResponseError as e:
            print(f"Error retrieving todos: {e}")
            return []
    
    def get_todo_by_id(self, todo_id: str) -> Optional[dict]:
        """
        Retrieve a specific todo item by ID.
        
        Args:
            todo_id (str): The ID of the todo item
            
        Returns:
            Optional[dict]: The todo item if found, None otherwise
        """
        try:
            item = self.container.read_item(item=todo_id, partition_key=todo_id)
            return item
            
        except exceptions.CosmosResourceNotFoundError:
            return None
        except exceptions.CosmosHttpResponseError as e:
            print(f"Error retrieving todo {todo_id}: {e}")
            return None
    
    def update_todo(self, todo_id: str, title: Optional[str] = None, 
                    description: Optional[str] = None, 
                    completed: Optional[bool] = None) -> Optional[dict]:
        """
        Update an existing todo item.
        
        Args:
            todo_id (str): The ID of the todo item
            title (str, optional): New title for the todo
            description (str, optional): New description for the todo
            completed (bool, optional): New completion status
            
        Returns:
            Optional[dict]: The updated todo item if successful, None otherwise
        """
        try:
            # First, get the existing item
            existing_item = self.get_todo_by_id(todo_id)
            if not existing_item:
                return None
            
            # Update fields if provided
            if title is not None:
                existing_item['title'] = title
            if description is not None:
                existing_item['description'] = description
            if completed is not None:
                existing_item['completed'] = completed
            
            existing_item['updated_at'] = datetime.utcnow().isoformat()
            
            # Replace the item in Cosmos DB
            updated_item = self.container.replace_item(
                item=existing_item,
                body=existing_item
            )
            return updated_item
            
        except exceptions.CosmosHttpResponseError as e:
            print(f"Error updating todo {todo_id}: {e}")
            return None
    
    def delete_todo(self, todo_id: str) -> bool:
        """
        Delete a todo item.
        
        Args:
            todo_id (str): The ID of the todo item to delete
            
        Returns:
            bool: True if deletion was successful, False otherwise
        """
        try:
            self.container.delete_item(item=todo_id, partition_key=todo_id)
            return True
            
        except exceptions.CosmosResourceNotFoundError:
            return False
        except exceptions.CosmosHttpResponseError as e:
            print(f"Error deleting todo {todo_id}: {e}")
            return False
    
    def get_todos_by_status(self, completed: bool) -> List[dict]:
        """
        Retrieve todos filtered by completion status.
        
        Args:
            completed (bool): Filter by completion status
            
        Returns:
            List[dict]: List of filtered todo items
        """
        try:
            query = "SELECT * FROM c WHERE c.completed = @completed ORDER BY c.created_at DESC"
            items = list(self.container.query_items(
                query=query,
                parameters=[{"name": "@completed", "value": completed}],
                enable_cross_partition_query=True
            ))
            return items
            
        except exceptions.CosmosHttpResponseError as e:
            print(f"Error retrieving todos by status: {e}")
            return []
