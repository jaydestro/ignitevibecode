# Project Overview

This repository is a Flask web application that allows users to manage their tasks and to-do lists. It is built using Flask 3.0.0 and Python, integrated with Azure Cosmos DB for NoSQL document storage, and uses the Azure Cosmos DB vNext Preview Emulator for local development.

## Repository Information

- **Project Type**: Python web application
- **Primary Language**: Python 3.8+
- **Framework**: Flask 3.0.0
- **Database**: Azure Cosmos DB for NoSQL
- **Frontend**: Bootstrap 5 with responsive design
- **Local Development**: Docker-based Azure Cosmos DB emulator

## Folder Structure

- `/app.py`: Main Flask application with web routes and REST API endpoints
- `/cosmos_db_client.py`: Database abstraction layer with CRUD operations
- `/config.py`: Centralized configuration and SSL warning suppression
- `/run.py`: Enhanced startup script with connection validation
- `/templates/`: Bootstrap 5 HTML templates with responsive design
- `/setup_emulator.bat` and `/setup_emulator.sh`: Cross-platform emulator setup scripts
- `/test_setup.py`: Environment validation and dependency checking

## Libraries and Frameworks

- Flask 3.0.0 for the web application framework
- Azure Cosmos DB SDK for Python for database operations
- Bootstrap 5 and Font Awesome 6 for the frontend UI
- Python-dotenv for environment variable management
- urllib3 for HTTP client operations with SSL configuration

## Build and Development Instructions

### Environment Setup
Always run the emulator setup script before starting development:
- Windows: `.\setup_emulator.bat`
- Unix/Linux/macOS: `./setup_emulator.sh`

### Installation Steps
1. Always install dependencies first: `pip install -r requirements.txt`
2. Ensure Azure Cosmos DB emulator is running on port 8081
3. Validate environment setup: `python test_setup.py`
4. Start the application: `python run.py`

### Testing and Validation
- Run environment validation: `python test_setup.py`
- Check application health: `curl http://localhost:5000/health`
- Verify emulator connectivity before making changes
- Test CRUD operations after any database-related modifications

## Coding Standards

- Use Flask 3.0+ syntax and modern Python patterns
- Follow PEP 8 style guidelines with meaningful variable names
- Always include try-catch blocks for database operations
- Implement flash messaging for user action confirmation
- Use environment variables for sensitive configuration
- Apply Bootstrap 5 components and utilities for UI
- Use `connection_verify=False` for local emulator SSL connections
- Implement document ID-based partitioning for Cosmos DB scalability
- Use session consistency level for optimal database performance
- Handle CosmosResourceNotFoundError and CosmosHttpResponseError gracefully

## UI Guidelines

- Use Bootstrap 5 with modern responsive design patterns
- Apply cosmic-gradient CSS class for Azure branding theme
- Implement proper ARIA labels and semantic HTML structure
- Ensure mobile-first responsive design across all viewports
- Use Font Awesome icons for consistent visual elements

## Environment Configuration

Required environment variables:
```env
COSMOS_ENDPOINT=https://localhost:8081
COSMOS_KEY=[Azure Cosmos DB Emulator Key]
DATABASE_NAME=TodoAppDB
CONTAINER_NAME=TodoItems
```

The application includes specialized SSL warning suppression for local emulator development using `urllib3.disable_warnings()` while maintaining production SSL security readiness. All SSL configuration is centralized in `config.py`.

## Common Development Tasks

When adding new features:
1. Database operations: Extend cosmos_db_client.py with new methods
2. API endpoints: Add routes to app.py with proper error handling  
3. UI components: Create/update templates with Bootstrap 5 patterns
4. Configuration: Update config.py for new environment variables

When modifying database schema:
1. Maintain flexibility: Use optional fields for backward compatibility
2. Update client methods: Modify cosmos_db_client.py CRUD operations
3. Test validation: Ensure existing data remains accessible
4. Document changes: Update README.md with schema modifications

When enhancing UI:
1. Bootstrap components: Use Bootstrap 5 utility classes and components
2. Responsive design: Test across mobile, tablet, and desktop breakpoints
3. Azure theme: Maintain cosmic-gradient branding consistency
4. User feedback: Implement flash messages for user actions

## Troubleshooting Patterns

SSL Certificate Warnings:
- Root cause: Azure Cosmos DB Emulator uses self-signed certificates
- Solution: SSL suppression configuration in config.py
- Production: Environment-based configuration switches to proper SSL validation

Database Connection Issues:
- Validation: Use run.py connection testing before application startup
- Error handling: Implement graceful degradation when database unavailable
- Recovery: Automatic retry patterns for transient connection failures

Container Startup Problems:
- Emulator setup: Use provided setup scripts (setup_emulator.bat/sh)
- Port conflicts: Verify port 8081 availability before starting emulator
- Resource requirements: Ensure adequate system resources for Docker containers

## Testing & Validation

Automated testing approach:
- Environment validation: Use test_setup.py for dependency verification
- Database testing: Test CRUD operations against local emulator
- UI testing: Validate responsive design across device sizes
- Error scenarios: Test database unavailability and recovery patterns

Manual testing checklist:
- Todo creation, reading, updating, deletion (CRUD operations)
- Responsive design on mobile, tablet, desktop viewports
- Flash message display for user actions
- Error handling when database unavailable
- SSL warning suppression in development environment

## Deployment Considerations

Azure production deployment:
- Managed identity: Configure Azure Managed Identity for authentication
- Environment variables: Set production Cosmos DB connection strings
- SSL configuration: Enable proper SSL validation for production endpoints
- Performance: Consider connection pooling and caching strategies

Security best practices:
- Authentication: Implement proper user authentication for production
- Input validation: Validate and sanitize all user inputs
- HTTPS enforcement: Force HTTPS in production environments
- Secret management: Use Azure Key Vault for sensitive configuration

## Code Review Standards

Required checks:
- Environment variable usage instead of hardcoded values
- Proper exception handling for all database operations
- Bootstrap 5 responsive design implementation
- Flash message integration for user feedback
- SSL configuration appropriate for environment (dev/prod)

Quality metrics:
- Error coverage: All database operations must include exception handling
- User experience: All actions must provide clear user feedback
- Security: No hardcoded credentials or sensitive data in code
- Maintainability: Clear separation of concerns between modules
