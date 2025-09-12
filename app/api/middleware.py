from typing import Optional

from fastapi import Request, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.keycloak import keycloak_manager


class KeycloakMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.security = HTTPBearer()

    async def dispatch(self, request: Request, call_next):
        # Skip middleware for certain paths (like login, register, etc.)
        skip_paths = [
            "/api/v1/login", 
            "/api/v1/register", 
            "/api/v1/docs", 
            "/api/v1/redoc", 
            "/api/v1/openapi.json", 
            "/docs", 
            "/redoc", 
            "/api/v1/keycloak/login",
            "/api/v1/keycloak/users"
        ]
        if any(request.url.path.startswith(skip_path) for skip_path in skip_paths):
            request.state.user = None
            response = await call_next(request)
            return response

        # Extract token from Authorization header
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            request.state.user = None
            response = await call_next(request)
            return response

        try:
            # Parse the bearer token
            scheme, token = auth_header.split()
            if scheme.lower() != "bearer":
                request.state.user = None
                response = await call_next(request)
                return response
        except ValueError:
            request.state.user = None
            response = await call_next(request)
            return response

        # Validate token with Keycloak
        user_info = keycloak_manager.get_user_info(token)
        if not user_info:
            request.state.user = None
            response = await call_next(request)
            return response

        # Add user info to request state
        request.state.user = user_info
        response = await call_next(request)
        return response