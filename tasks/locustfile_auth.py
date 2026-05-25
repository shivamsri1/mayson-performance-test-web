from locust import HttpUser, between
from config.settings import settings
from tests.auth_test import LoginOnlySequence

class MaysonLoginOnlyTest(HttpUser):
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [LoginOnlySequence]