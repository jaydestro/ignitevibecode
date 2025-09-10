# Fix Database Connection Issues

Diagnose and resolve database connectivity problems in the Flask todo application.

## Common Issues to Check

Reference these key files for troubleshooting:

- SSL configuration in [config.py](../../config.py)
- Connection patterns in [cosmos_db_client.py](../../cosmos_db_client.py)
- Environment validation in [test_setup.py](../../test_setup.py)
- Startup validation in [run.py](../../run.py)

## Debugging Steps

Follow this troubleshooting sequence:

1. Verify Azure Cosmos DB emulator is running on port 8081
2. Check SSL warning suppression configuration in config.py
3. Validate environment variables are properly set
4. Test connection using the patterns from run.py
5. Ensure `connection_verify=False` for local emulator SSL handling

## Resolution Patterns

Apply these established solutions:

- Use urllib3.disable_warnings() for development SSL warnings
- Implement graceful degradation when database unavailable  
- Add automatic retry patterns for transient connection failures
- Maintain environment-based configuration switching for production readiness

## Validation

Test the fixes using:

- The test_setup.py validation script
- Manual CRUD operations through the application
- Both web interface and REST API endpoints
- SSL warning verification in development environment

Ensure all database operations include comprehensive exception handling and user-friendly error messages with flash messaging.
