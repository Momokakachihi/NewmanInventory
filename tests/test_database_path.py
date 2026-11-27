import os
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import index


class DatabasePathTests(unittest.TestCase):
    def test_override_uses_separate_persistent_database(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "inventory.db"
            with patch.dict(os.environ, {"NEWMAN_DATABASE_PATH": str(path)}):
                with closing(index.connect_database()) as connection:
                    index.setup_database(connection)
                    connection.execute(
                        "INSERT INTO motorcycles (vin, status, created_at) VALUES (?, ?, ?)",
                        ("TEST-FRAME", "IN_WAREHOUSE", "2026-01-01"),
                    )
                    connection.commit()
                with closing(index.connect_database()) as connection:
                    index.setup_database(connection)
                    count = connection.execute("SELECT COUNT(*) FROM motorcycles").fetchone()[0]
                self.assertEqual(count, 1)

    def test_without_override_uses_default_path(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "default.db"
            with patch.dict(os.environ):
                os.environ.pop("NEWMAN_DATABASE_PATH", None)
                with patch.object(index, "DATABASE_FILE", str(path)):
                    with closing(index.connect_database()) as connection:
                        index.setup_database(connection)
            self.assertTrue(path.is_file())


if __name__ == "__main__":
    unittest.main()
