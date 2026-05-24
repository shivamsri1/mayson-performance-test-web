# Onboarding Guide

Welcome to the Mayson Performance Testing Framework! This onboarding manual will help you write your first custom performance scenario within 10 minutes.

## 10-Minute Tutorial: Add a New Scenario Step

If you need to load test a new API endpoint, follow these three steps:

### Step 1: Add your endpoint to `apis/endpoints.py`
Open `apis/endpoints.py` and register the path:
```python
NEW_SERVICE = "/sigma/api/v1/new-service"
```

### Step 2: Add your request body payload to `payloads/`
Create a helper function to export your dictionary payload inside the appropriate payloads module:
```python
def get_new_service_payload(custom_id):
    return {
        "id": custom_id,
        "type": "custom"
    }
```

### Step 3: Write your scenario step inside `tests/`
Write a new testing function using your endpoint and payload. Use standard python blocks:
```python
from apis.endpoints import Endpoints
from payloads.collection_payloads import get_new_service_payload
from utils.headers import get_auth_headers

def perform_custom_action(client, user_state):
    headers = get_auth_headers(user_state.get("token"))
    payload = get_new_service_payload(user_state.get("collection_id"))
    
    with client.post(Endpoints.NEW_SERVICE, json=payload, headers=headers) as resp:
        if resp.status_code == 200:
            print("Successfully executed custom action!")
```

### Step 4: Hook your step inside `tests/full_flow_test.py`
Open `tests/full_flow_test.py` and invoke your new step inside the list of tasks:
```python
    @task
    def step_10_custom_action(self):
        if "token" in self.user_state:
            my_test.perform_custom_action(self.client, self.user_state)
```
That's it! Your test runner automatically picks up the new action step.
