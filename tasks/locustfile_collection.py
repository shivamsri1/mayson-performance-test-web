from locust import HttpUser, between
from config.settings import settings
from tests.collection_test import CollectionSequence

class MaysonCollectionTest(HttpUser):
    wait_time = between(1, 3)
    host = settings.BASE_URL
    tasks = [CollectionSequence]