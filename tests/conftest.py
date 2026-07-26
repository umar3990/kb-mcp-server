import os
from unittest.mock import MagicMock

import pytest

os.environ.setdefault("PGHOST", "localhost")
os.environ.setdefault("PGPORT", "5433")
os.environ.setdefault("PGDATABASE", "test")
os.environ.setdefault("PGUSER", "test")
os.environ.setdefault("PGPASSWORD", "test")
os.environ.setdefault("ORGANIZATION_ID", "1")
os.environ.setdefault("OLLAMA_URL", "http://localhost:11434")
os.environ.setdefault("OLLAMA_EMBEDDING_MODEL", "nomic-embed-text")


@pytest.fixture
def make_mock_connection():
    def _make(rows):
        cursor = MagicMock()
        cursor.fetchall.return_value = rows
        cursor.__enter__.return_value = cursor
        cursor.__exit__.return_value = False

        connection = MagicMock()
        connection.cursor.return_value = cursor
        connection.__enter__.return_value = connection
        connection.__exit__.return_value = False

        return connection, cursor

    return _make
