from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from app.api.keycloak_deps_global import KeycloakUser
from app.core.keycloak import keycloak_manager

router = APIRouter(prefix="/keycloak", tags=["keycloak"])


class UserCreateRequest(BaseModel):
    """Request model for creating a new user in Keycloak."""
    username: str
    email: str
    password: str
    first_name: str = ""
    last_name: str = ""


class UserLoginRequest(BaseModel):
    """Request model for user login via Keycloak."""
    username: str
    password: str


class UserLoginResponse(BaseModel):
    """Response model for a successful user login."""
    access_token: str
    token_type: str = "bearer"


@router.get("/userinfo")
def get_user_info(user: KeycloakUser):
    """Retrieves the information for the currently authenticated user.

    This endpoint is protected and requires a valid Keycloak access token.
    The user information is extracted from the token by the authentication
    middleware.

    Args:
        user: The authenticated Keycloak user object, injected by dependency.

    Returns:
        A dictionary containing the user's information from the token.
    """
    return user


# @router.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user_data: UserCreateRequest):
#     """Creates a new user in Keycloak. (Currently disabled)
#
#     This endpoint allows for the creation of a new user directly within the
#     Keycloak realm.
#
#     Args:
#         user_data: The data for the new user, including username, email, and password.
#
#     Returns:
#         A success message if the user is created.
#
#     Raises:
#         HTTPException: If the user creation fails.
#     """
#     success = keycloak_manager.create_user(
#         username=user_data.username,
#         email=user_data.email,
#         password=user_data.password,
#         first_name=user_data.first_name,
#         last_name=user_data.last_name
#     )
    
#     if not success:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Failed to create user in Keycloak"
#         )
    
#     return {"message": "User created successfully"}


@router.post("/login", response_model=UserLoginResponse)
def login_user(credentials: UserLoginRequest):
    """Authenticates a user with Keycloak and returns an access token.

    This endpoint takes a username and password, authenticates them against
    the Keycloak server, and returns a JWT access token upon success.

    Args:
        credentials: The user's login credentials (username and password).

    Returns:
        A response containing the access token.

    Raises:
        HTTPException: If the authentication fails due to invalid credentials.
    """
    access_token = keycloak_manager.authenticate_user(
        username=credentials.username,
        password=credentials.password
    )
    
    if not access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    return UserLoginResponse(access_token=access_token)