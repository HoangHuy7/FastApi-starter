from fastapi.routing import APIRouter


import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from app.api.keycloak_deps_global import KeycloakUser

router: APIRouter = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", summary="Get current user", description="Get current user information from Keycloak authentication")
def read_user_me(current_user: KeycloakUser) -> Any:
    """Retrieves the profile for the currently authenticated user.

    This endpoint is protected and requires a valid Keycloak access token.
    It returns the user information that was decoded from the JWT token
    by the authentication middleware.

    Args:
        current_user: The authenticated Keycloak user object, injected by the
                      `KeycloakUser` dependency.

    Returns:
        The user's profile information as a dictionary.
    """
    return current_user