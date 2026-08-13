"""
Tests for GET /activities endpoint.

AAA Pattern: Arrange-Act-Assert
- Arrange: Set up test client and any necessary data
- Act: Execute the endpoint call
- Assert: Verify the response structure and content
"""

import pytest


class TestGetActivities:
    """Test the GET /activities endpoint."""
    
    def test_get_activities_returns_200(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /activities.
        Assert: Verify status code is 200.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/activities")
        
        # Assert
        assert response.status_code == 200, "Should return 200 OK"
    
    def test_get_activities_returns_dict(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /activities.
        Assert: Verify response is a dictionary.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/activities")
        data = response.json()
        
        # Assert
        assert isinstance(data, dict), "Response should be a dictionary"
        assert len(data) > 0, "Should return at least one activity"
    
    def test_get_activities_contains_expected_fields(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /activities.
        Assert: Verify each activity has required fields.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        required_fields = {"description", "schedule", "max_participants", "participants"}
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_name, str), f"Activity name should be string"
            assert isinstance(activity_data, dict), f"Activity data should be dict"
            assert required_fields.issubset(activity_data.keys()), \
                f"Activity '{activity_name}' missing required fields. Has: {activity_data.keys()}"
    
    def test_get_activities_participants_is_list(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /activities.
        Assert: Verify participants field is always a list.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_data["participants"], list), \
                f"Activity '{activity_name}' participants should be a list"
    
    def test_get_activities_participants_are_strings(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /activities.
        Assert: Verify all participants are email strings.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for activity_name, activity_data in activities.items():
            for participant in activity_data["participants"]:
                assert isinstance(participant, str), \
                    f"Participant in '{activity_name}' should be string, got {type(participant)}"
                assert "@" in participant, \
                    f"Participant in '{activity_name}' should be email format"
    
    def test_get_activities_includes_known_activities(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /activities.
        Assert: Verify known activities are present.
        """
        # Arrange
        expected_activities = ["Chess Club", "Programming Class", "Gym Class"]
        
        # Act
        response = client.get("/activities")
        activities = response.json()
        
        # Assert
        for expected_activity in expected_activities:
            assert expected_activity in activities, \
                f"Expected activity '{expected_activity}' not found in response"
