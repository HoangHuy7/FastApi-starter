import asyncio
import logging

import sentry_sdk
import uvicorn
import os
import sys
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.routing import APIRoute
from starlette.middleware.cors import CORSMiddleware

from app.api.main import api_router
from app.api.middleware import KeycloakMiddleware
from app.core.config import settings
from app.core.logger_config import get_logger
from app.initial import scan_module, get_service

import os
import importlib

import os
import importlib
import pkgutil

from app.services.services import ServiceB

logger = get_logger(__name__)


def initialize_components(base_package: str):
    """
    Scan tất cả module trong package base_package,
    bao gồm subpackages, và import những module có @component
    """
    try:
        package = importlib.import_module(base_package)
    except ImportError as e:
        print(f"Could not import package {base_package}: {e}")
        return

    if hasattr(package, "__path__"):
        # package có __path__ → có thể chứa subpackages
        for finder, module_name, is_pkg in pkgutil.walk_packages(package.__path__, package.__name__ + "."):
            try:
                importlib.import_module(module_name)
                print(f"Imported module: {module_name}")
            except Exception as e:
                print(f"Warning: Could not import module {module_name}: {e}")
    else:
        # module đơn lẻ
        try:
            importlib.import_module(base_package)
            print(f"Imported module: {base_package}")
        except Exception as e:
            print(f"Warning: Could not import module {base_package}: {e}")


initialize_components("app.services")


def custom_generate_unique_id(route: APIRoute) -> str:
    return f"{route.tags[0]}-{route.name}"


if settings.SENTRY_DSN and settings.ENVIRONMENT != "local":
    sentry_sdk.init(dsn=str(settings.SENTRY_DSN), enable_tracing=True)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    generate_unique_id_function=custom_generate_unique_id,
)

# Set all CORS enabled origins
if settings.all_cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.all_cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Add Keycloak middleware after CORS middleware
app.add_middleware(KeycloakMiddleware)


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description if hasattr(app, 'description') else "API with Swagger + Bearer Token",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Keycloak JWT token authentication"
        }
    }
    # Apply global security
    # openapi_schema["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi

app.include_router(api_router, prefix=settings.API_V1_STR)


@app.on_event("startup")
async def startup_event():
    from app.services.base_service import BaseService
    service_b: BaseService = get_service(ServiceB)
    result_b = await service_b.do()
    logger.info("ServiceB result: %s", result_b)


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
        workers=1,
    )
