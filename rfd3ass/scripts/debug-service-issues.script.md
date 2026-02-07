# Debug Service Issues Script

## Purpose
This script helps developers debug production service issues by providing a structured approach to identify and resolve problems.

## How to Use
1. Provide a description of the issue you're experiencing
2. The script will guide you through a systematic debugging process
3. Follow the steps to identify the root cause
4. Implement and verify the fix

## Debugging Workflow

### Step 1: Define the Issue
```
Define the issue you're experiencing:
<issue_description>
```

### Step 2: Gather Information
```
Gather information about the issue:
<issue_description>
```

### Step 3: Analyze Logs
```
Analyze logs related to the issue:
<issue_description>
<logs>
```

### Step 4: Identify Root Cause
```
Identify the root cause of the issue:
<issue_description>
<analysis_results>
```

### Step 5: Implement Fix
```
Implement a fix for the issue:
<root_cause>
```

### Step 6: Verify Fix
```
Verify the fix resolves the issue:
<fix_implementation>
```

## Example

### Issue Description
The user service is returning 500 errors when trying to create a new user with an email that already exists in the system.

### Gather Information
- **Service**: User Service
- **Endpoint**: POST /users
- **Error Code**: 500 Internal Server Error
- **Error Message**: "An unexpected error occurred"
- **Affected Users**: All users trying to register with existing emails
- **Frequency**: 100% of attempts

### Analyze Logs
```
[ERROR] 2023-06-01T12:34:56Z UserService - Error creating user: duplicate key value violates unique constraint "users_email_key"
[ERROR] 2023-06-01T12:34:56Z UserService - Stack trace: ...
```

### Identify Root Cause
The root cause is that the User Service is not handling the duplicate email error gracefully. When a user tries to register with an email that already exists, the database throws a unique constraint violation, but the service is not catching this exception and is instead returning a generic 500 error.

### Implement Fix
```python
def create_user(user_data):
    try:
        # Check if email already exists
        existing_user = db.query(User).filter_by(email=user_data['email']).first()
        if existing_user:
            return {"error": "Email already exists"}, 409
        
        # Create new user
        new_user = User(**user_data)
        db.add(new_user)
        db.commit()
        return {"id": new_user.id, "email": new_user.email}, 201
    except Exception as e:
        db.rollback()
        # Log the error
        logger.error(f"Error creating user: {str(e)}")
        return {"error": "An unexpected error occurred"}, 500
```

### Verify Fix
1. Test creating a user with a new email - should succeed with 201 status code
2. Test creating a user with an existing email - should return 409 status code with "Email already exists" message
3. Monitor the service for any new errors

## Common Issues and Fixes

### Database Connection Issues
- **Symptom**: Service unable to connect to database
- **Root Cause**: Network issues, database server down, incorrect connection string
- **Fix**: Check network connectivity, verify database status, validate connection string

### Memory Leaks
- **Symptom**: Service memory usage increasing over time
- **Root Cause**: Unclosed resources, circular references, inefficient caching
- **Fix**: Use memory profiling tools, close resources properly, optimize caching

### Performance Issues
- **Symptom**: Slow response times, high CPU usage
- **Root Cause**: Unoptimized queries, inefficient algorithms, resource contention
- **Fix**: Optimize database queries, use caching, implement rate limiting

### Security Issues
- **Symptom**: Unauthorized access, data breaches
- **Root Cause**: Missing authentication, weak passwords, SQL injection vulnerabilities
- **Fix**: Implement proper authentication, use secure password hashing, validate input data