from locust import SequentialTaskSet, task
from utils.logger import logger
from utils.helpers import get_users_list
from tests import auth_test, collection_test, crud_test, deployment_test
import random

# Load users from JSON data file
test_users = get_users_list()

class APIWorkflowSequence(SequentialTaskSet):
    """
    Main performance workflow task set.
    Executes sequentially: Login -> Workspace -> AI Description -> Create -> Update -> DB -> CRUD -> Deploy -> Status
    """
    
    def on_start(self):
        """Pick a test user at random when a simulated user thread spins up."""
        self.user_state = {}
        if not test_users:
            raise ValueError("No users found in data/users.json! Please populate user credentials.")
        self.user_data = random.choice(test_users)
            
        logger.info(f"Starting test and opening connection for user: {self.user_data['email_id']}")

    def on_stop(self):
        """Clean up user state and connections when a simulated user exits."""
        self.user_state.clear()
        logger.info(f"Closed connection and cleaned up session for user: {self.user_data['email_id']}")

    @task
    def step_1_login(self):
        auth_test.perform_login(self.client, self.user_state, self.user_data["email_id"], self.user_data["password"])
        
    @task
    def step_2_get_workspace(self):
        if self.user_state.get("token") and not self.user_state.get("verification_failed"):
            collection_test.get_workspace(self.client, self.user_state)
            
    @task
    def step_3_list_collections(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            collection_test.list_collections(self.client, self.user_state)
            
    @task
    def step_3b_ai_description(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            collection_test.generate_ai_description(self.client, self.user_state)
            
    @task
    def step_4_create_collection(self):
        if self.user_state.get("token") and self.user_state.get("workspace_id"):
            collection_test.create_collection(self.client, self.user_state)
            
    @task
    def step_5_update_collection(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            collection_test.update_collection(self.client, self.user_state)
            
    @task
    def step_6_assign_database(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            collection_test.assign_database(self.client, self.user_state)
            
    @task
    def step_7_create_crud_apis(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            crud_test.create_crud_apis(self.client, self.user_state)
            
    @task
    def step_8_create_deployment(self):
        if self.user_state.get("token") and self.user_state.get("collection_id"):
            deployment_test.create_deployment(self.client, self.user_state)
            
    @task
    def step_9_deployment_status(self):
        if self.user_state.get("token") and self.user_state.get("deployment_id"):
            deployment_test.check_deployment_status(self.client, self.user_state)
