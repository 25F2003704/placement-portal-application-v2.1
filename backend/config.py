class Config:
    SECRET_KEY = "SCRETKEY123"

    SQLALCHEMY_DATABASE_URI = "sqlite:///placement_portal.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "secret123"