# Flask Todo App with Azure Cosmos DB for NoSQL

A modern Flask todo application demonstrating integration with Azure Cosmos DB for NoSQL using the local vNext preview emulator.

## 🚀 Features

- ✅ Create, read, update, and delete todos
- ✅ Mark todos as complete/incomplete
- ✅ Modern Bootstrap UI with responsive design
- ✅ Azure Cosmos DB for NoSQL integration
- ✅ Local development with Azure Cosmos DB emulator
- ✅ RESTful API endpoints
- ✅ Error handling and flash messages
- ✅ Statistics dashboard

## 🛠️ Prerequisites

- **Python 3.8+**
- **Docker Desktop** - Required for running the Azure Cosmos DB emulator
- **Git** (optional, for cloning)

## 📋 Azure Cosmos DB Emulator vNext Preview

This application uses the new Linux-based Azure Cosmos DB emulator (vNext Preview) which runs as a Docker container. The emulator provides:

- Full Azure Cosmos DB API for NoSQL compatibility
- Local development without Azure subscription
- HTTPS support with self-signed certificates
- Data Explorer for interactive data management

### Key Features Supported:
- ✅ Create and read documents
- ✅ CRUD operations
- ✅ Batch operations
- ✅ Change Feed
- ✅ TTL expiration
- ✅ Partitioned collections

## 🔧 Installation & Setup

### 1. Clone or Download the Project

```bash
git clone <repository-url>
cd ignitevibecode
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start Azure Cosmos DB Emulator

#### Option A: Use Setup Script (Recommended)

**Windows:**
```cmd
setup_emulator.bat
```

**macOS/Linux:**
```bash
chmod +x setup_emulator.sh
./setup_emulator.sh
```

#### Option B: Manual Docker Command

```bash
docker run --detach --publish 8081:8081 --publish 1234:1234 mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:vnext-preview --protocol https
```

### 4. Verify Emulator is Running

- **Cosmos DB Endpoint**: https://localhost:8081
- **Data Explorer**: http://localhost:1234

Wait for the emulator to fully initialize (may take 30-60 seconds).

### 5. Run the Flask Application

```bash
python app.py
```

The application will be available at: **http://localhost:5000**

## 🔑 Configuration

The application uses the following configuration (stored in `.env`):

```env
# Azure Cosmos DB Configuration
COSMOS_ENDPOINT=https://localhost:8081
COSMOS_KEY=C2y6yDjf5/R+ob0N8A7Cgv30VRDJIWEHLM+4QDU5DE2nQ9nDuVTqobD4b8mGGyPMbIZnqyMsEcaGQy67XIw/Jw==

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True

# Cosmos DB Database and Container Names
DATABASE_NAME=TodoApp
CONTAINER_NAME=todos
```

> **Note**: The Cosmos DB key shown is the default emulator key and is safe for local development.

## 📁 Project Structure

```
ignitevibecode/
├── app.py                 # Main Flask application
├── cosmos_db_client.py    # Cosmos DB client class
├── config.py             # Centralized configuration and SSL management
├── run.py                # Enhanced startup script with validation
├── test_setup.py         # Environment validation and testing
├── requirements.txt       # Python dependencies
├── .env                   # Environment configuration
├── setup_emulator.sh      # Linux/Mac emulator setup script
├── setup_emulator.bat     # Windows emulator setup script
├── README.md             # This file
├── .github/
│   ├── copilot-instructions.md    # GitHub Copilot repository instructions
│   └── prompts/                   # Reusable GitHub Copilot prompts
│       ├── flask-todo-development.prompt.md
│       ├── add-todo-feature.prompt.md
│       ├── fix-database-connection.prompt.md
│       ├── update-ui-components.prompt.md
│       └── deploy-to-azure.prompt.md
└── templates/
    ├── base.html         # Base template with Bootstrap theming
    ├── index.html        # Main todo list page
    ├── edit.html         # Edit todo page
    ├── 404.html          # 404 error page
    └── 500.html          # 500 error page
```

## 🌐 API Endpoints

The application provides both web interface and REST API endpoints:

### Web Routes
- `GET /` - Main todo list page
- `POST /add` - Add new todo
- `GET /toggle/<todo_id>` - Toggle todo completion
- `GET /delete/<todo_id>` - Delete todo
- `GET|POST /edit/<todo_id>` - Edit todo

### REST API
- `GET /api/todos` - Get all todos (JSON)
- `POST /api/todos` - Create new todo (JSON)
- `PUT /api/todos/<todo_id>` - Update todo (JSON)
- `DELETE /api/todos/<todo_id>` - Delete todo (JSON)

## 📊 Data Model

Each todo item has the following structure:

```json
{
    "id": "todo_2025-01-10T12:00:00_1234",
    "title": "Sample Todo",
    "description": "Optional description",
    "completed": false,
    "created_at": "2025-01-10T12:00:00.000Z",
    "updated_at": "2025-01-10T12:00:00.000Z"
}
```

## 🔧 Azure Cosmos DB Client Features

The `CosmosDBClient` class provides:

- **Automatic initialization** of database and container
- **SSL verification disabled** for local emulator compatibility
- **Comprehensive error handling** with Azure Cosmos DB exceptions
- **CRUD operations** with proper typing
- **Query support** for filtering todos by status
- **Connection management** with retry logic

### Key Security Practices Implemented:
- ✅ Managed Identity ready (for Azure deployment)
- ✅ Environment-based configuration
- ✅ Proper exception handling
- ✅ Resource cleanup
- ✅ Parameterized queries

## 🐛 Troubleshooting

### Emulator Issues

1. **Container won't start**: Ensure Docker Desktop is running
2. **Connection refused**: Wait for emulator initialization (30-60 seconds)
3. **SSL certificate errors**: The client disables SSL verification for local development

### Application Issues

1. **Import errors**: Run `pip install -r requirements.txt`
2. **Database connection errors**: Verify emulator is running on port 8081
3. **Port conflicts**: Change Flask port in `app.py` if needed

### Common Commands

```bash
# Check emulator status
docker ps

# View emulator logs
docker logs cosmos-emulator

# Stop emulator
docker stop cosmos-emulator

# Start emulator (if already created)
docker start cosmos-emulator

# Remove emulator container
docker rm cosmos-emulator
```

## 🤖 GitHub Copilot Integration

This project includes comprehensive GitHub Copilot configuration for consistent development assistance:

### Repository Instructions
- **`.github/copilot-instructions.md`** - Repository-wide custom instructions that provide GitHub Copilot with context about the project architecture, coding standards, and best practices.

### Specialized Prompts
Located in `.github/prompts/`, these reusable prompts provide targeted assistance:

- **`flask-todo-development.prompt.md`** - General Flask todo app development guidance
- **`add-todo-feature.prompt.md`** - Adding new features to the existing application
- **`fix-database-connection.prompt.md`** - Troubleshooting database connectivity issues
- **`update-ui-components.prompt.md`** - UI/UX enhancement and Bootstrap component updates
- **`deploy-to-azure.prompt.md`** - Production deployment preparation and Azure configuration

### Using GitHub Copilot with this Project

1. **In VS Code**: Open Copilot Chat → Click paperclip icon → Select "Prompt..." → Choose appropriate prompt file
2. **Repository Context**: Copilot automatically uses the instructions file for repository-aware suggestions
3. **Consistent Results**: All prompts reference existing code patterns and maintain established architecture

This ensures that GitHub Copilot provides assistance that follows the project's established patterns for Flask routing, Azure Cosmos DB integration, Bootstrap UI components, and SSL configuration management.

## 🔍 Development Notes

### Azure Cosmos DB Best Practices Implemented:

1. **Connection Management**: Single client instance with connection pooling
2. **Error Handling**: Comprehensive exception handling for all Cosmos DB operations
3. **Partition Key**: Uses document ID as partition key for even distribution
4. **Query Optimization**: Enables cross-partition queries where necessary
5. **Resource Management**: Proper cleanup and resource disposal

### Security Considerations:

- Default emulator key is used (safe for local development only)
- SSL verification disabled for local emulator
- Ready for managed identity when deploying to Azure
- Environment-based configuration

## 📚 References

- [Azure Cosmos DB Emulator Linux Documentation](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)
- [Azure Cosmos DB Python SDK](https://docs.microsoft.com/en-us/python/api/overview/azure/cosmos-readme)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with the local emulator
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

Built with ❤️ using Flask and Azure Cosmos DB for NoSQL
