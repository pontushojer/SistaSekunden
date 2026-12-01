"""Smoke test: import the app and render the index page with fake departures."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app as app_module

app_module.TEST = True
client = app_module.app.test_client()
response = client.get("/")
assert response.status_code == 200, response.status_code
assert b"<html" in response.data.lower()
print("Smoke test OK")
