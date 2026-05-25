from locust import HttpUser, between
from config.settings import settings
from tests.full_flow_test import APIWorkflowSequence

class MaysonFullFlowTest(HttpUser):
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [APIWorkflowSequence]