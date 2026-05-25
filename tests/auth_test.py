from apis.endpoints import Endpoints
from payloads.auth_payloads import get_login_payload
from utils.headers import get_base_headers, get_auth_headers
from utils.logger import logger
from utils.token_manager import token_manager
from utils.auth import extract_token
from locust import SequentialTaskSet, task

class LoginOnlySequence(SequentialTaskSet):
    """
    Standalone task set for testing Login API only.
    Each virtual user gets a dedicated account via Token Manager.
    """
    
    def on_start(self):
        self.user_state = {}
        # Assign a dedicated account for this virtual user
        email, password = token_manager.assign_account()
        self.user_data = {"email_id": email, "password": password}
        logger.info(f"Opened session for user: {self.user_data['email_id']}")
        
        # Try to use cached token first (major optimization)
        cached_token, workspace_id = token_manager.get_cached_token(email)
        if cached_token:
            logger.info(f"Using cached token for: {email}")
            self.user_state["token"] = cached_token
            self.user_state["user_email"] = email
            self.user_state["using_cached_token"] = True
            
            # Try to get workspace_id if cached
            if workspace_id:
                self.user_state["workspace_id"] = workspace_id
            else:
                # Fetch workspace details if not in cache
                fetch_user_details(self.client, self.user_state)
                if self.user_state.get("workspace_id"):
                    # Update cached token with workspace_id
                    token_manager.cache_token(email, cached_token, self.user_state["workspace_id"])
            return
        
        # No valid cached token, proceed with login
        self.user_state["using_cached_token"] = False

    def on_stop(self):
        self.user_state.clear()
        logger.info(f"Closed session for user: {self.user_data['email_id']}")

    @task
    def step_1_login(self):
        # Skip login if using cached token
        if self.user_state.get("using_cached_token"):
            logger.info(f"Skipping login - using cached token for {self.user_data['email_id']}")
            return
        perform_login(self.client, self.user_state, self.user_data["email_id"], self.user_data["password"])

def perform_login(client, user_state, email, password):
    """Executes the login API and stores the token."""
    logger.info(f"Attempting login for user: {email}")
    payload = get_login_payload(email, password)
    
    with client.post(Endpoints.LOGIN, json=payload, headers=get_base_headers(), catch_response=True, name="1. Login API") as response:
        if response.status_code in [200, 201]:
            data = response.json()
            response_code = data.get("response_code")
            message = data.get("message", "")
            
            # Check for account verification requirement
            if "not verified" in message.lower():
                logger.warning(f"Account not verified: {email}")
                user_state["token"] = None
                user_state["verification_failed"] = True
                response.failure(f"Account not verified: {message}")
                return
            
            # Check for failed login
            if response_code != 200:
                logger.error(f"Login failed: {data}")
                response.failure(f"Login failed: {message}")
                return
                
            # Extract token
            token = extract_token(data)
            
            if not token:
                logger.error(f"Login response missing token. Response: {data}")
                response.failure(f"Login response missing token: {message}")
                return
                
            user_state["token"] = token
            user_state["user_email"] = email
            
            # Fetch user details to get workspace_id
            fetch_user_details(client, user_state)
            
            # Cache token with workspace_id for future use
            workspace_id = user_state.get("workspace_id")
            token_manager.cache_token(email, token, workspace_id)
            
            logger.info("Login successful")
            response.success()
        else:
            logger.error(f"Login failed: {response.text}")
            response.failure(f"Login Failed with status {response.status_code}")

def fetch_user_details(client, user_state):
    """Fetches user details to get the workspace_id."""
    token = user_state.get("token")
    if not token:
        return
    
    headers = get_auth_headers(token)
    
    # Use workspace list API to get workspace_id
    list_url = "/sigma/api/v1/workspace/list"
    with client.get(list_url, headers=headers, catch_response=True, name="2. List Workspaces API") as response:
        if response.status_code == 200:
            data = response.json()
            workspaces = data.get("value", [])
            if workspaces and isinstance(workspaces, list):
                workspace_id = workspaces[0].get("workspace_id")
                user_state["workspace_id"] = workspace_id
                logger.info(f"Workspace ID obtained: {workspace_id}")
                response.success()
            else:
                logger.error(f"No workspaces found. Response: {data}")
                response.failure("No workspaces found")
        else:
            logger.error(f"Failed to fetch workspaces: {response.text}")
            response.failure(f"Workspace List API failed: {response.status_code}")
