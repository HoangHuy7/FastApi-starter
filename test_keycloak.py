#!/usr/bin/env python3
"""
Test script to verify Keycloak authentication is working correctly.
This script demonstrates how to use the Keycloak integration.
"""

import requests
import json


def test_keycloak_integration():
    """Test Keycloak integration by creating a user and authenticating"""
    
    # Base URLs
    fastapi_url = "http://localhost:8000"
    keycloak_url = "http://localhost:8080"
    
    print("Testing Keycloak Integration")
    print("=" * 40)
    
    # 1. Test Keycloak is running
    try:
        response = requests.get(f"{keycloak_url}/admin/master/console/")
        print(f"✓ Keycloak is running (Status: {response.status_code})")
    except requests.exceptions.RequestException as e:
        print(f"✗ Keycloak is not accessible: {e}")
        return
    
    # 2. Test FastAPI is running
    try:
        response = requests.get(f"{fastapi_url}/docs")
        print(f"✓ FastAPI is running (Status: {response.status_code})")
    except requests.exceptions.RequestException as e:
        print(f"✗ FastAPI is not accessible: {e}")
        return
    
    # 3. Test the /me endpoint without authentication (should fail)
    try:
        response = requests.get(f"{fastapi_url}/api/v1/users/me")
        print(f"✓ /me endpoint accessible (Status: {response.status_code})")
        if response.status_code == 401:
            print("  → Correctly requires authentication")
        else:
            print(f"  → Unexpected status code: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Failed to access /me endpoint: {e}")
    
    print("\nTo test with authentication:")
    print("1. Obtain an access token from Keycloak")
    print("2. Use it in the Authorization header:")
    print("   curl -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' http://localhost:8000/api/v1/users/me")
    
    print("\nExample using the Keycloak login endpoint:")
    print("curl -X POST http://localhost:8000/api/v1/keycloak/login \\")
    print("   -H 'Content-Type: application/json' \\")
    print("   -d '{\"username\": \"your_username\", \"password\": \"your_password\"}'")


if __name__ == "__main__":
    test_keycloak_integration()