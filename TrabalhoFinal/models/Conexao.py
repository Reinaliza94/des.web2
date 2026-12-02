import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DATABASE_URL = "sqlite:///{}".format(os.path.join(BASE_DIR, "project.db"))
DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
Base = declarative_base()
engine = create_engine(DATABASE_URL)
