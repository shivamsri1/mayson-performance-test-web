from apis.endpoints import Endpoints
from payloads.crud_payloads import get_create_crud_payload
from utils.headers import get_auth_headers
from utils.logger import logger
from utils.token_manager import token_manager
from locust import SequentialTaskSet, task
import random

# Load test users list
test_users = []

def get_users():
    """Lazy load users to avoid circular import issues."""
    global test_users
    if not test_users:
        from utils.helpers import get_users_list
        test_users = get_users_list()
    return test_users

class CrudSequence(SequentialTaskSet):
    """
    Standalone task set for testing CRUD API creation.
    Requires collection_id in user_state.
    """
    
    def on_start(self):
        self.user_state = {}
        users = get_users()
        if not users:
            raise ValueError("No users found in data/users.json!")
        self.user_data = random.choice(users)
        logger.info(f"Opened session for user: {self.user_data['email_id']}")

    def on_stop(self):
        self.user_state.clear()
        logger.info(f"Closed session for user: {self.user_data['email_id']}")

    @task
    def step_1_login(self):
        from tests.auth_test import perform_login
        perform_login(self.client, self.user_state, self.user_data["email_id"], self.user_data["password"])

    @task
    def step_2_get_workspace(self):
        if "token" in self.user_state:
            from tests.collection_test import get_workspace
            get_workspace(self.client, self.user_state)

    @task
    def step_3_create_collection(self):
        if "token" in self.user_state and "workspace_id" in self.user_state:
            from tests.collection_test import create_collection
            create_collection(self.client, self.user_state)

    @task
    def step_4_create_crud_apis(self):
        if "token" in self.user_state and "collection_id" in self.user_state:
            create_crud_apis(self.client, self.user_state)

def create_crud_apis(client, user_state):
    """Creates CRUD APIs for the collection."""
    collection_id = user_state.get("collection_id")
    workspace_id = user_state.get("workspace_id")
    
    if not collection_id or not workspace_id:
        return
        
    headers = get_auth_headers(user_state.get("token"))
    payload = get_create_crud_payload(collection_id, workspace_id)
    
    with client.post(Endpoints.CREATE_CRUD_API, json=payload, headers=headers, catch_response=True, name="7. Create CRUD APIs") as response:
        if response.status_code in [200, 201]:
            logger.info("CRUD APIs created successfully")
            response.success()
        else:
            logger.error(f"Failed to create CRUD APIs: {response.text}")
            response.failure(f"Create CRUD API failed: {response.status_code}")
