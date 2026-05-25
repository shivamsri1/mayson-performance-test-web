from locust import HttpUser, between
from config.settings import settings
from tests.deployment_test import DeploymentSequence

class MaysonDeploymentTest(HttpUser):
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [DeploymentSequence]