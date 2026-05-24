from apis.endpoints import Endpoints
from payloads.deployment_payloads import get_create_deployment_payload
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

class DeploymentSequence(SequentialTaskSet):
    """
    Standalone task set for testing Deployment APIs.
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
            from tests.collection_test import get_workspace
            get_workspace(self.client, self.user_state)

    @task
    def step_3_create_collection(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            from tests.collection_test import create_collection
            create_collection(self.client, self.user_state)

    @task
    def step_4_create_deployment(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            create_deployment(self.client, self.user_state)

    @task
    def step_5_check_status(self):
        if self.user_state.get("token") and self.user_state.get("deployment_id"):
            check_deployment_status(self.client, self.user_state)

def create_deployment(client, user_state):
    """Initiates an async deployment and stores the deployment ID."""
    collection_id = user_state.get("collection_id")
    if not collection_id:
        return
        
    headers = get_auth_headers(user_state.get("token"))
    payload = get_create_deployment_payload(collection_id)
    
    with client.post(Endpoints.CREATE_DEPLOYMENT, json=payload, headers=headers, catch_response=True, name="8. Create Deployment API") as response:
        if response.status_code in [200, 201]:
            data = response.json()
            # Extract deployment ID from nested 'value'
            deployment_id = data.get("value", {}).get("deployment_id") or data.get("deployment_id") or "deploy_dummy123"
            user_state["deployment_id"] = deployment_id
            logger.info(f"Deployment created with ID: {deployment_id}")
            response.success()
        else:
            logger.error(f"Failed to create deployment: {response.text}")
            response.failure(f"Create Deployment API failed: {response.status_code}")

def check_deployment_status(client, user_state):
    """Checks the status of the ongoing deployment."""
    deployment_id = user_state.get("deployment_id")
    collection_id = user_state.get("collection_id")
    
    if not deployment_id or not collection_id:
        return
        
    url = Endpoints.DEPLOYMENT_STATUS.format(deployment_id=deployment_id)
    # The API also passes collection_id as a query parameter based on the curl
    url = f"{url}?collection_id={collection_id}"
    
    headers = get_auth_headers(user_state.get("token"))
    
    with client.get(url, headers=headers, catch_response=True, name="9. Deployment Status API") as response:
        if response.status_code == 200:
            logger.info("Successfully checked deployment status")
            response.success()
        else:
            logger.error(f"Failed to check deployment status: {response.text}")
            response.failure(f"Deployment Status API failed: {response.status_code}")
