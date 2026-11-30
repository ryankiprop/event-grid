import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    # Security
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-key-change-me"

    # Database — DATABASE_URL is required (no production credentials as fallback)
    _database_url = os.environ.get("DATABASE_URL")
    if not _database_url:
        raise ValueError("DATABASE_URL environment variable is required")
    SQLALCHEMY_DATABASE_URI = _database_url

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Configure PostgreSQL-specific settings
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
        "pool_size": 5,
        "max_overflow": 10,
        "connect_args": {
            "connect_timeout": 5,
            "sslmode": "require" if "sslmode=" in (_database_url or "") or "neon.tech" in (_database_url or "") else "prefer",
            "keepalives": 1,
            "keepalives_idle": 30,
            "keepalives_interval": 10,
            "keepalives_count": 5,
        },
        "future": True,
        "echo": False,
        "poolclass": None,
    }

    # JWT Configuration
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")
    if not JWT_SECRET_KEY:
        raise ValueError("JWT_SECRET_KEY environment variable is required")
    JWT_ACCESS_TOKEN_EXPIRES = int(
        os.getenv("JWT_ACCESS_TOKEN_EXPIRES", 604800)
    )  # 7 days

    # Cloudinary Configuration
    CLOUDINARY_CLOUD_NAME = os.environ.get("CLOUDINARY_CLOUD_NAME")
    CLOUDINARY_API_KEY = os.environ.get("CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET = os.environ.get("CLOUDINARY_API_SECRET")

    # Email Configuration
    SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY")
    MAIL_DEFAULT_SENDER = os.environ.get("MAIL_DEFAULT_SENDER", "noreply@eventlync.com")

    # Frontend Configuration
    FRONTEND_URL = os.getenv("FRONTEND_URL", "https://event-grid-gilt.vercel.app")

    # CORS Configuration
    CORS_ORIGINS = [FRONTEND_URL]
    _extra_origins = os.getenv("CORS_ORIGINS")
    if _extra_origins:
        CORS_ORIGINS.extend(
            [origin.strip() for origin in _extra_origins.split(",") if origin.strip()]
        )

    # File Uploads
    UPLOAD_FOLDER = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads"
    )
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload size
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}

    # Session Configuration
    SESSION_COOKIE_SECURE = os.getenv("FLASK_ENV") == "production"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Environment
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    DEBUG = FLASK_ENV == "development"

    # API Configuration
    API_PREFIX = "/api/v1"
    SWAGGER_UI_DOC_EXPANSION = "list"

    # Rate Limiting
    RATELIMIT_DEFAULT = "200 per day;50 per hour"
