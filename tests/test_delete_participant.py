"""
Tests for DELETE /activities/{activity_name}/participants/{email} endpoint.

AAA Pattern: Arrange-Act-Assert
- Arrange: Set up test client, activity, and participant to delete
- Act: Send DELETE request to remove participant
- Assert: Verify response and that participant was removed from activities
"""

import pytest


class TestDeleteParticipant:
    """Test the DELETE /activities/{activity_name}/participants/{email} endpoint."""
    
    def test_delete_participant_success_returns_200(self, client, reset_activities):
        """
        Arrange: Get an existing participant from Chess Club.
        Act: Send DELETE request to remove that participant.
        Assert: Verify status code is 200.
        """
        # Arrange
        activity_name = "Chess Club"
        email = "michael@mergington.edu"  # Known to exist in Chess Club
        
        # Act
        response = client.delete(f"/activities/{activity_name}/participants/{email}")
        
        # Assert
        assert response.status_code == 200, \
            f"Expected 200, got {response.status_code}: {response.text}"
    
    def test_delete_participant_removes_from_list(self, client, reset_activities):
        """
        Arrange: Get an existing participant from Chess Club.
        Act: Send DELETE request, then GET /activities to verify.
        Assert: Participant should no longer appear in activities list.
        """
        # Arrange
        activity_name = "Chess Club"
        email = "michael@mergington.edu"
        
        # Act - Delete participant
        response = client.delete(f"/activities/{activity_name}/participants/{email}")
        
        # Assert - Delete was successful
        assert response.status_code == 200
        
        # Assert - Participant was removed
        activities_response = client.get("/activities")
        activities = activities_response.json()
        assert email not in activities[activity_name]["participants"], \
            f"{email} should be removed from {activity_name}"
    
    def test_delete_nonexistent_participant_returns_404(self, client, reset_activities):
        """
        Arrange: Create activity name and non-existent email.
        Act: Send DELETE request for non-existent participant.
        Assert: Verify status code is 404.
        """
        # Arrange
        activity_name = "Chess Club"
        email = "nonexistent@mergington.edu"
        
        # Act
        response = client.delete(f"/activities/{activity_name}/participants/{email}")
        
        # Assert
        assert response.status_code == 404, \
            f"Expected 404 for non-existent participant, got {response.status_code}"
        data = response.json()
        assert "not found" in data.get("detail", "").lower(), \
            f"Error message should mention not found. Got: {data}"
    
    def test_delete_from_nonexistent_activity_returns_404(self, client, reset_activities):
        """
        Arrange: Create non-existent activity name and email.
        Act: Send DELETE request to non-existent activity.
        Assert: Verify status code is 404.
        """
        # Arrange
        activity_name = "Nonexistent Activity"
        email = "student@mergington.edu"
        
        # Act
        response = client.delete(f"/activities/{activity_name}/participants/{email}")
        
        # Assert
        assert response.status_code == 404, \
            f"Expected 404 for non-existent activity, got {response.status_code}"
    
    def test_delete_participant_returns_message(self, client, reset_activities):
        """
        Arrange: Get an existing participant.
        Act: Send DELETE request.
        Assert: Response contains message confirming removal.
        """
        # Arrange
        activity_name = "Programming Class"
        email = "emma@mergington.edu"
        
        # Act
        response = client.delete(f"/activities/{activity_name}/participants/{email}")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        message = data.get("message", "")
        assert email in message, f"Message should contain email. Got: {message}"
        assert activity_name in message, f"Message should contain activity name. Got: {message}"
    
    def test_delete_keeps_other_participants(self, client, reset_activities):
        """
        Arrange: Get an activity with multiple participants.
        Act: Delete one participant.
        Assert: Other participants remain in the activity.
        """
        # Arrange
        activity_name = "Chess Club"
        # Chess Club has: michael@mergington.edu, daniel@mergington.edu
        email_to_remove = "michael@mergington.edu"
        email_to_keep = "daniel@mergington.edu"
        
        # Act
        response = client.delete(f"/activities/{activity_name}/participants/{email_to_remove}")
        
        # Assert - Deletion succeeded
        assert response.status_code == 200
        
        # Assert - Other participants still present
        activities_response = client.get("/activities")
        activities = activities_response.json()
        assert email_to_keep in activities[activity_name]["participants"], \
            f"{email_to_keep} should still be in {activity_name}"
        assert email_to_remove not in activities[activity_name]["participants"], \
            f"{email_to_remove} should be removed"
    
    def test_delete_multiple_from_same_activity(self, client, reset_activities):
        """
        Arrange: Get an activity with multiple participants.
        Act: Delete multiple participants sequentially.
        Assert: All deletions succeed and participants are removed.
        """
        # Arrange
        activity_name = "Chess Club"
        email1 = "michael@mergington.edu"
        email2 = "daniel@mergington.edu"
        
        # Act - Delete first participant
        response1 = client.delete(f"/activities/{activity_name}/participants/{email1}")
        
        # Act - Delete second participant
        response2 = client.delete(f"/activities/{activity_name}/participants/{email2}")
        
        # Assert - Both deletions succeeded
        assert response1.status_code == 200
        assert response2.status_code == 200
        
        # Assert - Both are removed
        activities_response = client.get("/activities")
        activities = activities_response.json()
        assert email1 not in activities[activity_name]["participants"]
        assert email2 not in activities[activity_name]["participants"]
        assert len(activities[activity_name]["participants"]) == 0
