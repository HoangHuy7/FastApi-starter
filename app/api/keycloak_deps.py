from typing import Annotated, Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.keycloak import keycloak_manager


security = HTTPBearer()


def get_keycloak_user(credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]) -> dict:
    """Get Keycloak user from access token"""
    token = credentials.credentials
    user_info = keycloak_manager.get_user_info(token)
    
    if not user_info:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user_info


KeycloakUser = Annotated[dict, Depends(get_keycloak_user)]