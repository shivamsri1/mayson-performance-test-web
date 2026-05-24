# Framework Guide

This document explains the internal architectural decisions and code organization of the Mayson API Performance Testing Framework.

## Folder Structure & Separation of Concerns

The framework isolates components so junior QA engineers can easily scale and modify specific layers without impacting the runner engine:

```
mayson-performance-test1/
├── apis/            # Defines strictly API url pathing (Endpoints class)
├── payloads/        # Simple functions generating JSON body objects
├── tests/           # Executable test modules (auth, collections, crud, deployments)
├── utils/           # Helper scripts (Headers, CSV parsing, data structures)
└── data/            # JSON and test fixtures
```

### 1. Centralized API Path Routing (`apis/endpoints.py`)
URLs should never be hardcoded inside standard requests. They must be registered as string variables or dynamic formatter parameters:
```python
WORKSPACE = "/sigma/api/v1/workspace/{workspace_id}"
```

### 2. Isolated Payloads (`payloads/`)
Payload generation functions should only prepare standard dictionaries. Avoid dynamic logical branching or importing standard library dependencies inside this layer:
```python
def get_login_payload(email, password):
    return {
        "email_id": email,
        "password": password
    }
```

### 3. Modular Tests (`tests/`)
Each file focuses on a distinct application feature (e.g. `crud_test.py` strictly tests CRUD endpoints). These files export simple functions taking `client` (representing Locust HttpUser instance) and `user_state` dictionary:
```python
def create_collection(client, user_state):
    ...
```

### 4. Dynamic Variable Handlers (`utils/auth.py`)
Authentication validation and dynamic metadata extraction should be modularly decoupled into standard helper utilities.
