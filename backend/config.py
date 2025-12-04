import dotenv
import os

dotenv.load_dotenv()

DB_URL = os.getenv('DB_URL')
ADMIN_PSW = os.getenv('ADMIN_PSW')