from typing import Annotated, Optional, Dict, Any

from fastapi import Depends, HTTPException, status, Request


def get_keycloak_user_from_request(request: Request) -> Optional[Dict[str, Any]]:
    """Get Keycloak user from request state"""
    return getattr(request.state, 'user', None)


def get_current_keycloak_user(request: Request) -> Dict[str, Any]:
    """Get current Keycloak user from request state, raising an exception if not authenticated"""
    user = getattr(request.state, 'user', None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated via Keycloak",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


KeycloakUser = Annotated[Dict[str, Any], Depends(get_current_keycloak_user)]
OptionalKeycloakUser = Annotated[Optional[Dict[str, Any]], Depends(get_keycloak_user_from_request)]