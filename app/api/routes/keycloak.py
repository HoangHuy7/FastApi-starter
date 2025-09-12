from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from app.api.keycloak_deps_global import KeycloakUser
from app.core.keycloak import keycloak_manager

router = APIRouter(prefix="/keycloak", tags=["keycloak"])


class UserCreateRequest(BaseModel):
    username: str
    email: str
    password: str
    first_name: str = ""
    last_name: str = ""


class UserLoginRequest(BaseModel):
    username: str
    password: str


class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.get("/userinfo")
def get_user_info(user: KeycloakUser):
    """Get user info from Keycloak"""
    return user


# @router.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user_data: UserCreateRequest):
#     """Create a new user in Keycloak"""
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
    """Authenticate user with Keycloak and return access token"""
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