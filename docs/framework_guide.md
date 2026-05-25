# Framework Guide

Detailed explanation of the Mayson Performance Testing Framework architecture and components.

---

## Architecture Overview

The framework follows a **layered architecture** with clear separation of concerns:

```
locustfile.py (Entry Point)
    ↓
tests/ (Test Sequences)
    ↓
payloads/ (Request Builders)
    ↓
apis/endpoints.py (URL Definitions)
    ↓
utils/ (Helpers & Managers)
    ↓
config/ (Settings)
```

---

## Core Components

### 1. locustfile.py (Entry Point)

The main Locust file defines `HttpUser` classes that simulate virtual users.

**Available Test Classes:**

| Class | Task Set | Purpose |
|-------|----------|---------|
| `MaysonFullFlowTest` | `APIWorkflowSequence` | Complete E2E workflow |
| `MaysonLoginOnlyTest` | `LoginOnlySequence` | Auth testing only |
| `MaysonCollectionTest` | `CollectionSequence` | Collection APIs |
| `MaysonCrudTest` | `CrudSequence` | CRUD operations |
| `MaysonDeploymentTest` | `DeploymentSequence` | Deployment APIs |

### 2. tests/ (Test Sequences)

Each test file contains a `SequentialTaskSet` that defines the API workflow:

```python
from locust import SequentialTaskSet, task

class LoginOnlySequence(SequentialTaskSet):
    def on_start(self):      # Called when user starts
        self.login()
    
    @task
    def login(self):         # Individual API task
        ...
```

**Task Execution Order:**
1. `on_start()` - Initialize user session
2. `@task` decorated methods - Executed in order
3. `on_stop()` - Cleanup when user ends

### 3. payloads/ (Request Builders)

Factory functions that return properly formatted request bodies:

```python
def get_login_payload(email, password):
    return {
        "email_id": email,
        "password": password,
        "source": "performance_test"
    }
```

**Available Payloads:**
- `auth_payloads.py` - Login, logout payloads
- `collection_payloads.py` - Collection CRUD payloads
- `crud_payloads.py` - CRUD entity payloads
- `deployment_payloads.py` - Deployment payloads

### 4. apis/endpoints.py

Centralized API endpoint definitions:

```python
class Endpoints:
    LOGIN = "/api/auth/login"
    WORKSPACE = "/api/workspace"
    CREATE_COLLECTION = "/api/collections"
```

### 5. utils/ (Utilities)

| Module | Purpose |
|--------|---------|
| `token_manager.py` | Round-robin account assignment + token caching |
| `headers.py` | HTTP header construction |
| `helpers.py` | User data loading, common functions |
| `logger.py` | Structured logging |

---

## Key Features

### Token Management

The `TokenManager` singleton handles:
- **Account Assignment** - Round-robin distribution to virtual users
- **Token Caching** - Reuses valid tokens to reduce auth calls
- **Workspace ID Tracking** - Maintains context across requests

```python
# Each virtual user gets dedicated account
email, password = token_manager.assign_account()

# Cache successful auth for reuse
token_manager.cache_token(email, token, workspace_id)

# Retrieve cached token
token, workspace_id = token_manager.get_cached_token(email)
```

### Sequential Task Sets

Tests use `SequentialTaskSet` to ensure deterministic execution order:

```python
class CollectionSequence(SequentialTaskSet):
    @task(1)
    def login(self): ...      # Runs first
    
    @task(2)
    def create_workspace(self): ...  # Runs second
    
    @task(3)
    def create_collection(self): ...  # Runs third
```

### Data-Driven Testing

Users are loaded from `data/users.json`:

```python
[
  {
    "email_id": "user1@mayson.dev",
    "password": "password123"
  }
]
```

---

## Configuration

### Environment Selection

```bash
# Windows PowerShell
$env:ENV="prod"

# Linux/Mac
export ENV=prod

# Or inline
$env:ENV="prod"; locust -f locustfile.py
```

### settings.py Logic

```python
env_type = os.getenv("ENV", "prod").lower()

if env_type == "dev":
    load_dotenv('config/dev.env')   # Development settings
else:
    load_dotenv('config/prod.env')  # Production settings
```

---

## Extending the Framework

### Adding a New Test Sequence

1. **Create payload builder** in `payloads/`:
```python
# payloads/new_payloads.py
def get_new_entity_payload(name):
    return {"name": name, "type": "test"}
```

2. **Create test sequence** in `tests/`:
```python
# tests/new_test.py
from locust import SequentialTaskSet, task

class NewSequence(SequentialTaskSet):
    @task
    def create_entity(self):
        self.client.post("/api/entities", json=get_new_entity_payload("test"))
```

3. **Register in locustfile.py**:
```python
from tests.new_test import NewSequence

class MaysonNewTest(HttpUser):
    tasks = [NewSequence]
```

### Adding New API Endpoints

Update `apis/endpoints.py`:
```python
class Endpoints:
    # Existing...
    NEW_ENDPOINT = "/api/v2/new"
```

---

## Request Flow Example

```
1. Virtual User Starts
   ↓
2. on_start() - Get assigned account
   ↓
3. Check token cache
   ├─ Token valid → Use cached token
   └─ No token → Call login API
   ↓
4. Execute task sequence
   ↓
5. Cache response data (token, workspace_id, etc.)
   ↓
6. on_stop() - Cleanup
```

---

## Error Handling

The framework handles common failures:

- **Auth failures** - Retries with fresh login
- **Network errors** - Locust automatic retries
- **Timeout errors** - Configurable in settings

Failed requests are logged to `reports/csv/` with:
- Timestamp
- Request details
- Error response
- Stack trace (if applicable)

---

## Performance Considerations

### Token Caching
- Default TTL: 3600 seconds (1 hour)
- Reduces auth API calls by ~90%
- Each user gets dedicated account

### User Distribution
- Round-robin assignment
- Prevents token collision
- Maximizes test coverage

### Parallel Execution
- Worker processes utilize all CPU cores
-建议: Worker数量 = CPU核心数 × 2