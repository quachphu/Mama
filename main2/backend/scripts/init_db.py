"""
Create all database tables from SQLAlchemy models (safe for fresh databases).
Uses create_all with checkfirst=True so it never fails if tables already exist.
"""
import sys
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import all models so SQLAlchemy registers them against Base
from app.db.base import Base
from app.db.session import engine
import app.models.user          # noqa: F401
import app.models.checkin       # noqa: F401
import app.models.doctor_patient # noqa: F401
import app.models.messaging     # noqa: F401
import app.models.admin         # noqa: F401
import app.models.materna       # noqa: F401

def main():
    logger.info("Creating database tables...")
    try:
        Base.metadata.create_all(engine, checkfirst=True)
        logger.info("Database tables ready.")
    except Exception as e:
        logger.error(f"Failed to create tables: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
