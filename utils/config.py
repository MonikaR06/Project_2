import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("ORANGEHRM_URL", "https://opensource-demo.orangehrmlive.com")
USERNAME = os.getenv("ORANGEHRM_USERNAME", "Admin")
PASSWORD = os.getenv("ORANGEHRM_PASSWORD", "admin123")
WAIT_SECONDS = int(os.getenv("WAIT_SECONDS", "15"))
