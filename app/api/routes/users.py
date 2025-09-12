from fastapi.routing import APIRouter


import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from app.api.keycloak_deps_global import KeycloakUser

router: APIRouter = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", summary="Get current user", description="Get current user information from Keycloak authentication")
def read_user_me(current_user: KeycloakUser) -> Any:
    """Get current user information from Keycloak authentication"""
    return current_user