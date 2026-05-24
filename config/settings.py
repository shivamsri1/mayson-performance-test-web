import os
from dotenv import load_dotenv

# Check target environment, default to 'prod' if not specified
env_type = os.getenv("ENV", "prod").lower()

if env_type == "dev":
    load_dotenv('config/dev.env')
else:
    load_dotenv('config/prod.env')

class Settings:
    ENV = env_type
    BASE_URL = os.getenv("BASE_URL", "https://cc1fbde45ead-in-south-01.mayson.dev")

settings = Settings()
