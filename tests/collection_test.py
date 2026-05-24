from apis.endpoints import Endpoints
from payloads.collection_payloads import (
    get_create_collection_payload,
    get_update_collection_payload,
    get_assign_database_payload,
    get_ai_description_payload
)
from utils.headers import get_auth_headers
from utils.logger import logger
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

class CollectionSequence(SequentialTaskSet):
    """
    Standalone task set for testing Collection APIs.
    Workflow: Login → Workspace → List Collections → Create → Update → Assign DB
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
        if self.user_state.get("token") and not self.user_state.get("verification_failed"):
            get_workspace(self.client, self.user_state)

    @task
    def step_3_list_collections(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            list_collections(self.client, self.user_state)

    @task
    def step_3b_ai_description(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            generate_ai_description(self.client, self.user_state)

    @task
    def step_4_create_collection(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            create_collection(self.client, self.user_state)

    @task
    def step_5_update_collection(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            update_collection(self.client, self.user_state)

    @task
    def step_6_assign_database(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            assign_database(self.client, self.user_state)

def get_workspace(client, user_state):
    """Fetches workspace list to get workspace_id from user_state."""
    token = user_state.get("token")
    headers = get_auth_headers(token)
    
    with client.get(Endpoints.WORKSPACE_LIST, headers=headers, catch_response=True, name="2. Workspace List API") as response:
        if response.status_code == 200:
            data = response.json()
            workspaces = data.get("value", [])
            if workspaces and isinstance(workspaces, list) and len(workspaces) > 0:
                workspace_id = workspaces[0].get("workspace_id")
                if workspace_id:
                    user_state["workspace_id"] = workspace_id
                    logger.info(f"Workspace ID obtained: {workspace_id}")
                    response.success()
                    return
            logger.error(f"No workspace_id found in response: {data}")
            response.failure("No workspace found in response")
        else:
            logger.error(f"Failed to fetch workspaces: {response.text}")
            response.failure(f"Workspace List API failed: {response.status_code}")

def list_collections(client, user_state):
    """Lists all collections for the workspace."""
    token = user_state.get("token")
    workspace_id = user_state.get("workspace_id")
    headers = get_auth_headers(token)
    
    url = Endpoints.LIST_COLLECTIONS.format(workspace_id=workspace_id)
    with client.get(url, headers=headers, catch_response=True, name="3. List Collections API") as response:
        if response.status_code == 200:
            data = response.json()
            collections = data.get("value", [])
            count = len(collections) if isinstance(collections, list) else 0
            logger.info(f"Found {count} collections in workspace {workspace_id}")
            response.success()
        else:
            logger.error(f"Failed to list collections: {response.text}")
            response.failure(f"List Collections API failed: {response.status_code}")

def generate_ai_description(client, user_state):
    """Generates an AI description for the collection."""
    headers = get_auth_headers(user_state.get("token"))
    import random
    import string
    from datetime import datetime
    
    # Create unique collection name with timestamp and random suffix
    timestamp = datetime.now().strftime("%H%M%S")
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
    user_identifier = user_state.get("user_email", "user")[0:8].replace("@", "").replace(".", "")
    unique_name = f"Test_{user_identifier}_{timestamp}_{random_suffix}"
    user_state["collection_name"] = unique_name
    payload = get_ai_description_payload(unique_name)
    
    with client.post(Endpoints.AI_DESCRIPTION, json=payload, headers=headers, catch_response=True, name="3. AI Description API") as response:
        if response.status_code in [200, 201]:
            data = response.json()
            description = data.get("value", {}).get("answer") or data.get("description", f"Generated description for {unique_name}")
            user_state["collection_description"] = description
            logger.info(f"AI Description generated for: {unique_name}")
            response.success()
        else:
            logger.error(f"Failed to generate AI description: {response.text}")
            response.failure(f"AI Description API failed: {response.status_code}")

def create_collection(client, user_state):
    """Creates a new collection and stores its dynamic ID."""
    import random
    import string
    from datetime import datetime
    
    headers = get_auth_headers(user_state.get("token"))
    
    # Generate unique collection name with timestamp and random suffix
    timestamp = datetime.now().strftime("%H%M%S")
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    user_identifier = user_state.get("user_email", "user")[0:8].replace("@", "").replace(".", "")
    unique_name = f"Test_{user_identifier}_{timestamp}_{random_suffix}"
    user_state["collection_name"] = unique_name
    
    desc = user_state.get("collection_description", f"Description for {unique_name}")
    workspace_id = user_state.get("workspace_id")
    
    payload = get_create_collection_payload(unique_name, desc, workspace_id)
    
    with client.post(Endpoints.CREATE_COLLECTION, json=payload, headers=headers, catch_response=True, name="5. Create Collection API") as response:
        if response.status_code in [200, 201]:
            data = response.json()
            # Extract dynamic collection ID from nested 'value'
            collection_id = data.get("value", {}).get("collection_id") or data.get("collection_id") or "coll_dummy123"
            user_state["collection_id"] = collection_id
            logger.info(f"Collection '{unique_name}' created with ID: {collection_id}")
            response.success()
        else:
            logger.error(f"Failed to create collection: {response.text}")
            response.failure(f"Create Collection API failed: {response.status_code}")

def update_collection(client, user_state):
    """Updates the created collection."""
    collection_id = user_state.get("collection_id")
    if not collection_id:
        return
        
    headers = get_auth_headers(user_state.get("token"))
    desc = user_state.get("collection_description", "Updated description")
    
    payload = get_update_collection_payload(collection_id, desc)
    
    with client.put(Endpoints.UPDATE_COLLECTION, json=payload, headers=headers, catch_response=True, name="6. Update Collection API") as response:
        if response.status_code in [200, 204]:
            logger.info("Collection updated successfully")
            response.success()
        else:
            logger.error(f"Failed to update collection: {response.text}")
            response.failure(f"Update Collection API failed: {response.status_code}")

def assign_database(client, user_state):
    """Assigns a database to the created collection."""
    collection_id = user_state.get("collection_id")
    if not collection_id:
        return
        
    headers = get_auth_headers(user_state.get("token"))
    payload = get_assign_database_payload(collection_id)
    
    with client.post(Endpoints.ASSIGN_DATABASE, json=payload, headers=headers, catch_response=True, name="7. Assign Database API") as response:
        if response.status_code in [200, 201]:
            logger.info("Database assigned successfully")
            response.success()
        else:
            logger.error(f"Failed to assign database: {response.text}")
            response.failure(f"Assign Database API failed: {response.status_code}")
