"""
A script to test authenticated access to the FastAPI application.

This script performs the following steps:
1.  Requests an access token from the Keycloak server using the direct grant
    (password) flow with admin credentials.
2.  If successful, it prints the access token.
3.  Uses the obtained access token to make a request to the protected
    `/api/v1/users/me` endpoint in the FastAPI application.
4.  Prints the response from the API, which should contain the user's
    information if the token is valid.

This script is intended to be run from an environment that can resolve the
`keycloak` hostname (e.g., within the same Docker network).
"""
import requests
import json

# First, let's get an access token from Keycloak
# Use the service name 'keycloak' instead of localhost when running inside Docker
keycloak_url = "http://keycloak:8080"
realm = "master"
client_id = "fastapi-client"
client_secret = "MeWxbsMfy6gJMEIfzF1TeffpE0APi5r2"
username = "admin"
password = "admin"

# Get access token
token_url = f"{keycloak_url}/realms/{realm}/protocol/openid-connect/token"
token_data = {
    "username": username,
    "password": password,
    "grant_type": "password",
    "client_id": client_id,
    "client_secret": client_secret
}

try:
    token_response = requests.post(token_url, data=token_data)
    token_response.raise_for_status()
    access_token = token_response.json()["access_token"]
    print("Successfully obtained access token")
    
    # Now test the /me endpoint
    api_url = "http://localhost:8000/api/v1/users/me"
    headers = {
        "Authorization": f"Bearer {access_token}"
    }
    
    response = requests.get(api_url, headers=headers)
    
    if response.status_code == 200:
        print("Successfully accessed /me endpoint")
        print("User info:", json.dumps(response.json(), indent=2))
    else:
        print(f"Failed to access /me endpoint. Status code: {response.status_code}")
        print("Response:", response.text)
        
except requests.exceptions.RequestException as e:
    print(f"Error making request: {e}")
except Exception as e:
    print(f"Error: {e}")