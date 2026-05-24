"""
Token Manager - Assigns accounts to virtual users in round-robin.
Each virtual user gets a dedicated account for distributed load testing.
"""
from utils.helpers import get_users_list
from utils.logger import logger
import threading

class TokenManager:
    """
    Manages account assignment for virtual users.
    Each virtual user gets assigned to a specific account (round-robin).
    """
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._tokens = {}  # email -> {token, workspace_id, verified}
        self._users = get_users_list()
        self._user_index = 0
        self._total_users = len(self._users)
        logger.info(f"TokenManager initialized with {self._total_users} accounts")
    
    def assign_account(self):
        """
        Assign the next available account to a virtual user (round-robin).
        Each virtual user gets their own dedicated account.
        """
        with self._lock:
            user = self._users[self._user_index]
            email = user["email_id"]
            password = user["password"]
            self._user_index = (self._user_index + 1) % self._total_users
            return email, password
    
    def cache_token(self, email, token, workspace_id=None):
        """Cache a successfully obtained token."""
        with self._lock:
            if email not in self._tokens:
                self._tokens[email] = {}
            self._tokens[email]["token"] = token
            self._tokens[email]["workspace_id"] = workspace_id
            self._tokens[email]["verified"] = True
    
    def get_cached_token(self, email):
        """Get cached token for an email."""
        token_data = self._tokens.get(email, {})
        if token_data.get("verified"):
            return token_data.get("token"), token_data.get("workspace_id")
        return None, None
    
    def get_stats(self):
        """Get statistics about token cache."""
        return {
            "total_accounts": self._total_users,
            "cached_tokens": len(self._tokens)
        }

# Global instance
token_manager = TokenManager()