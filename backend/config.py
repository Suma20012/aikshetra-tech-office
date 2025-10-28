import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "AIKshetratech Office Management"
    PROJECT_VERSION: str = "1.0.0"
    
    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "aikshetra_office")
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-here-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # GPS coordinates for office location (Bangalore example)
    OFFICE_LATITUDE: float = 12.9716
    OFFICE_LONGITUDE: float = 77.5946
    ALLOWED_RADIUS_KM: float = 5.0

settings = Settings()