from typing import Annotated, Optional, Dict, Any

from fastapi import Depends, HTTPException, status, Request


def get_keycloak_user_from_request(request: Request) -> Optional[Dict[str, Any]]:
    """Retrieves the Keycloak user information from the request state.

    This dependency function is used for optional authentication. It checks for
    user information attached to the request state by the `KeycloakMiddleware`
    and returns it if available.

    Args:
        request: The incoming FastAPI Request object.

    Returns:
        A dictionary with user information if the user is authenticated,
        otherwise None.
    """
    return getattr(request.state, 'user', None)


def get_current_keycloak_user(request: Request) -> Dict[str, Any]:
    """Retrieves the current Keycloak user, enforcing authentication.

    This dependency function requires a user to be authenticated via Keycloak.
    It retrieves the user information from the request state and raises an
    HTTP 401 Unauthorized error if the user is not found.

    Args:
        request: The incoming FastAPI Request object.

    Returns:
        A dictionary containing the authenticated user's information.

    Raises:
        HTTPException: If no authenticated user is found in the request state.
    """
    user = getattr(request.state, 'user', None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated via Keycloak",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


# Type alias for a dependency that provides the mandatory authenticated Keycloak user
KeycloakUser = Annotated[Dict[str, Any], Depends(get_current_keycloak_user)]

# Type alias for a dependency that provides an optional Keycloak user
OptionalKeycloakUser = Annotated[Optional[Dict[str, Any]], Depends(get_keycloak_user_from_request)]