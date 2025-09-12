from fastapi.routing import APIRouter


import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.api.keycloak_deps_global import KeycloakUser
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserPublic,
    UserRegister,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.utils import generate_new_account_email, send_email

router: APIRouter = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", summary="Get current user", description="Get current user information from Keycloak authentication")
def read_user_me(current_user: KeycloakUser) -> Any:
    """Get current user information from Keycloak authentication"""
    return current_user