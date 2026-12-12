import os
import unittest
from unittest.mock import patch

from app.main import app

class TestOlympusAPI(unittest.TestCase):

    def test_health(self):
        client = app.test_client()

        response = client.get("/health")

        self.assertEqual(response.status_code,200)
        self.assertEqual(response.get_json(),{"status":"ok"})

    def test_production_environment(self):
        client = app.test_client()

        with patch.dict(os.environ,{"OLYMPUS_ENV":"produccion"}):
            response = client.get("/")

        data = response.get_json()

        self.assertEqual(response.status_code,200)
        self.assertEqual(data["environment"], "produccion")
        self.assertEqual(data["version"], "0.1")


