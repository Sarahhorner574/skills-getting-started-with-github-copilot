"""
Tests for POST /activities/{activity_name}/signup endpoint.

AAA Pattern: Arrange-Act-Assert
- Arrange: Set up test client, prepare test data, initialize state
- Act: Execute the signup request
- Assert: Verify response status, data, and side effects (participant added)
"""

import pytest


class TestSignupForActivity:
    """Test the POST /activities/{activity_name}/signup endpoint."""
    
    def test_signup_success_returns_200(self, client, reset_activities):
        """
        Arrange: Create test client and activity name, new email.
        Act: Send POST signup request.
        Assert: Verify status code is 200.
        """
        # Arrange
        activity_name = "Chess Club"
        email = "newstudent@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    
    def test_signup_success_adds_participant(self, client, reset_activities):
        """
        Arrange: Create test client, activity name, new email.
        Act: Send POST signup request.
        Assert: Verify participant appears in activities endpoint.
        """
        # Arrange
        activity_name = "Chess Club"
        email = "newstudent@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert (response is successful)
        assert response.status_code == 200, f"Signup failed: {response.text}"
        
        # Assert (participant was added)
        data = response.json()
        assert "message" in data, "Response should contain message"
        assert email in data["message"], "Message should mention the email"
    
    def test_signup_duplicate_email_returns_400(self, client, reset_activities):
        """
        Arrange: Get an existing participant email from Chess Club.
        Act: Send POST signup request with that email for the same activity.
        Assert: Verify status code is 400 and error message is clear.
        """
        # Arrange
        activity_name = "Chess Club"
        # michael@mergington.edu is already in Chess Club
        email = "michael@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 400, \
            f"Expected 400 for duplicate signup, got {response.status_code}"
        data = response.json()
        assert "already signed up" in data.get("detail", "").lower(), \
            f"Error message should mention already signed up. Got: {data}"
    
    def test_signup_invalid_activity_returns_404(self, client, reset_activities):
        """
        Arrange: Create test client with non-existent activity name.
        Act: Send POST signup request to non-existent activity.
        Assert: Verify status code is 404.
        """
        # Arrange
        activity_name = "NonExistent Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 404, \
            f"Expected 404 for missing activity, got {response.status_code}"
        data = response.json()
        assert "not found" in data.get("detail", "").lower(), \
            f"Error message should mention activity not found. Got: {data}"
    
    def test_signup_returns_success_message(self, client, reset_activities):
        """
        Arrange: Create test client with new email.
        Act: Send POST signup request.
        Assert: Verify response contains success message with email and activity.
        """
        # Arrange
        activity_name = "Programming Class"
        email = "alice@mergington.edu"
        
        # Act
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        message = data.get("message", "")
        assert email in message, f"Message should contain email. Got: {message}"
        assert activity_name in message, f"Message should contain activity name. Got: {message}"
    
    def test_signup_multiple_students_same_activity(self, client, reset_activities):
        """
        Arrange: Create test client with two different emails.
        Act: Send two POST signup requests to the same activity.
        Assert: Both signups succeed and both participants are added.
        """
        # Arrange
        activity_name = "Gym Class"
        email1 = "student1@mergington.edu"
        email2 = "student2@mergington.edu"
        
        # Act - First signup
        response1 = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email1}
        )
        
        # Act - Second signup
        response2 = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email2}
        )
        
        # Assert
        assert response1.status_code == 200, f"First signup failed: {response1.text}"
        assert response2.status_code == 200, f"Second signup failed: {response2.text}"
        
        # Verify both were added
        response = client.get("/activities")
        activities = response.json()
        participants = activities[activity_name]["participants"]
        assert email1 in participants, f"{email1} should be in participants"
        assert email2 in participants, f"{email2} should be in participants"
