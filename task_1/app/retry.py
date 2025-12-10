import time
import logging
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

logger = logging.getLogger(__name__)

def wait_for_db(db_url: str, max_retries: int = 10, delay: int = 3):
    """Wait for database to become available."""
    for i in range(max_retries):
        try:
            engine = create_engine(db_url)
            with engine.connect() as conn:
                logger.info("Database connection successful")
                return True
        except OperationalError as e:
            logger.warning(f"Database connection failed (attempt {i+1}/{max_retries}): {e}")
            if i < max_retries - 1:
                time.sleep(delay)
    return False