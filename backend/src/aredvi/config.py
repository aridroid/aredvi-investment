import os
import logging


ALLOWED_ENVIRONMENTS = {
    "development",
    "test",
    "production",
}


logger = logging.getLogger(__name__)

def get_environment() -> str:
    environment = os.getenv("AREDVI_ENV", "development")

    if environment not in ALLOWED_ENVIRONMENTS:
        logger.error("Invalid environment: %s", environment)
        raise ValueError(f"Invalid environment: {environment}")

    return environment