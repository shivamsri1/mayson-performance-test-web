from locust import HttpUser, between
from config.settings import settings
from tests.full_flow_test import APIWorkflowSequence
from tests.auth_test import LoginOnlySequence
from tests.collection_test import CollectionSequence
from tests.crud_test import CrudSequence
from tests.deployment_test import DeploymentSequence

class MaysonFullFlowTest(HttpUser):
    """
    Runs the full E2E API load testing sequence.
    """
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [APIWorkflowSequence]

class MaysonLoginOnlyTest(HttpUser):
    """
    Runs only the Login API for isolated testing.
    """
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [LoginOnlySequence]

class MaysonCollectionTest(HttpUser):
    """
    Runs only the Collection APIs (workspace, create, update, assign DB).
    """
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [CollectionSequence]

class MaysonCrudTest(HttpUser):
    """
    Runs only the CRUD API creation.
    """
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [CrudSequence]

class MaysonDeploymentTest(HttpUser):
    """
    Runs only the Deployment APIs.
    """
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [DeploymentSequence]
