import os

from celery import Celery
from dotenv import load_dotenv

load_dotenv()

REDIS_HOST = os.getenv("REDIS_HOST")

app = Celery("tasks", broker=REDIS_HOST, backend=REDIS_HOST)
