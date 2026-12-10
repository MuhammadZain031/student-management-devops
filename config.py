import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-only-change-me")
    DATABASE = os.getenv("DATABASE_PATH", os.path.join(os.path.dirname(__file__), "data", "students.db"))
