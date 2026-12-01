"""PyMongo database client manager."""

import logging
from pymongo import MongoClient
from pymongo.database import Database
from pymongo.errors import PyMongoError

from app.core.config import get_settings

logger = logging.getLogger(__name__)


class MongoManager:
    """Manages a singleton PyMongo client and database reference."""

    def __init__(self) -> None:
        self._client: MongoClient | None = None

    def connect(self) -> None:
        """Initialize the PyMongo client using environment configuration."""
        if self._client is not None:
            return
        settings = get_settings()
        self._client = MongoClient(
            settings.mongodb_uri,
            serverSelectionTimeoutMS=3000,
        )
        logger.info("Initialized PyMongo client for database '%s'.", settings.mongodb_db_name)

    def close(self) -> None:
        """Close the active PyMongo client cleanly."""
        if self._client is not None:
            self._client.close()
            self._client = None
            logger.info("Closed PyMongo client connection.")

    def get_database(self) -> Database:
        """Return the configured MongoDB database handle."""
        if self._client is None:
            self.connect()
        assert self._client is not None
        return self._client[get_settings().mongodb_db_name]

    def ping(self) -> bool:
        """Check whether MongoDB is reachable without raising on connection failure."""
        try:
            db = self.get_database()
            db.command("ping")
            return True
        except PyMongoError:
            return False


mongo_manager = MongoManager()


def get_db() -> Database:
    """FastAPI dependency returning the active MongoDB database instance."""
    return mongo_manager.get_database()
