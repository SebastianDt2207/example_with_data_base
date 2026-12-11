import os
from dotenv import load_dotenv


load_dotenv()

user=os.getenv('DB_USER')
host=os.getenv('DB_HOST')
port=int(os.getenv('DB_PORT', 61031))
password=os.getenv('DB_PASSWORD')
database=os.getenv('DB_NOMBRE')


print(user, host, port, password, database)