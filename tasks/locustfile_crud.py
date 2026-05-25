from locust import HttpUser, between
from config.settings import settings
from tests.crud_test import CrudSequence

class MaysonCrudTest(HttpUser):
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [CrudSequence]