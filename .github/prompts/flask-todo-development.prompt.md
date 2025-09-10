# Flask Todo App Development Prompts

Create a new Flask todo application with Azure Cosmos DB integration following the established patterns in this repository.

## Setup and Environment

Use the existing setup scripts and configuration patterns:
- Follow the emulator setup process from [setup_emulator.bat](../../setup_emulator.bat) and [setup_emulator.sh](../../setup_emulator.sh)
- Reference the configuration management in [config.py](../../config.py)
- Use the validation patterns from [test_setup.py](../../test_setup.py)

## Database Operations

When creating database functionality, follow these patterns:
- Extend the CRUD operations pattern from [cosmos_db_client.py](../../cosmos_db_client.py)
- Use document ID-based partitioning for scalability
- Implement session consistency level for optimal performance
- Include comprehensive exception handling for CosmosResourceNotFoundError and CosmosHttpResponseError
- Always use `connection_verify=False` for local emulator SSL connections

## Web Application Structure

For Flask application development:
- Follow the routing and error handling patterns in [app.py](../../app.py)
- Implement both web UI and REST API endpoints for flexibility
- Use flash messaging for user feedback on all actions
- Apply comprehensive try-catch blocks for all database operations

## UI Development

Create responsive UI components using:
- Bootstrap 5 components and utilities following the patterns in [templates/](../../templates/)
- Apply the cosmic-gradient CSS class for Azure branding consistency
- Implement mobile-first responsive design across all viewports
- Include proper ARIA labels and semantic HTML structure
- Use Font Awesome icons for consistent visual elements

## Testing and Validation

Ensure quality through:
- Environment validation using the test_setup.py pattern
- CRUD operation testing against the local emulator
- Responsive design validation across device sizes
- Error scenario testing for database unavailability
- SSL warning suppression verification in development environment

## Code Standards

Generate code that follows:
- Flask 3.0+ syntax and modern Python patterns
- PEP 8 style guidelines with meaningful variable names
- Environment variables for sensitive configuration
- Centralized SSL configuration in config.py
- Clear separation of concerns between modules

Always validate that the generated code integrates properly with the existing Azure Cosmos DB emulator setup and maintains the established architecture patterns.
