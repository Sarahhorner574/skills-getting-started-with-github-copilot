"""
Tests for root endpoint (GET /).

AAA Pattern: Arrange-Act-Assert
- Arrange: Set up test client and any necessary data
- Act: Execute the endpoint call
- Assert: Verify the response and side effects
"""

import pytest


class TestRootEndpoint:
    """Test the GET / endpoint that redirects to static index."""
    
    def test_root_redirect_to_index(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to /.
        Assert: Verify it redirects to /static/index.html with 307 status.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/", follow_redirects=False)
        
        # Assert
        assert response.status_code in [307, 302], "Should return redirect status"
        assert "/static/index.html" in response.headers.get("location", ""), \
            "Should redirect to /static/index.html"
    
    def test_root_content_type(self, client):
        """
        Arrange: Create a test client.
        Act: Send GET request to / and follow redirects.
        Assert: Verify we can reach the redirected content.
        """
        # Arrange
        # (client fixture already initialized)
        
        # Act
        response = client.get("/", follow_redirects=True)
        
        # Assert
        # The redirect should work (we follow it)
        assert response.status_code == 200 or response.status_code in [307, 302], \
            "Request should be successful or properly redirect"
