from fastapi import APIRouter

from app.api.routes import users, utils
from app.api.routes import keycloak as keycloak_routes
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(keycloak_routes.router)

if settings.ENVIRONMENT == "local":
    api_router.include_router(utils.router)