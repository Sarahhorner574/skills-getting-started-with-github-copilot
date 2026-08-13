"""
Pytest configuration and fixtures for API tests.

Fixtures in this file are automatically discovered by pytest and available
to all test files in the tests/ directory.
"""

import pytest
from fastapi.testclient import TestClient
from src.app import app
from src.data import activities


@pytest.fixture
def client():
    """
    Arrange: Create and return a TestClient for the FastAPI app.
    
    The TestClient allows us to make HTTP requests to the app without 
    needing to run a server. Each test gets a fresh client instance.
    """
    return TestClient(app)


@pytest.fixture
def reset_activities():
    """
    Arrange: Reset activities to a known state before each test.
    
    This fixture yields control to the test, then resets activities after.
    Ensures tests don't interfere with each other by modifying shared state.
    """
    # Store the original activities state
    original_state = {
        name: {
            "description": activity["description"],
            "schedule": activity["schedule"],
            "max_participants": activity["max_participants"],
            "participants": activity["participants"].copy()
        }
        for name, activity in activities.items()
    }
    
    # Let the test run
    yield
    
    # Restore the original state after the test
    for name in activities:
        activities[name]["participants"] = original_state[name]["participants"].copy()
