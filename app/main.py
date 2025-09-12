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
from initial import scan_module, get_service

# Initialize services globally
# Add current directory to Python path to access services
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

# Scan all Python files in the parent directory that contain @component decorator
for filename in os.listdir(parent_dir):
    if filename.endswith('.py') and filename != 'singleton.py' and filename != '__init__.py':
        # Check if the file contains @component decorator
        file_path = os.path.join(parent_dir, filename)
        try:
            with open(file_path, 'r') as f:
                content = f.read()
                if '@component' in content:
                    module_name = filename[:-3]  # Remove .py extension
                    scan_module(module_name)
        except Exception as e:
            print(f"Warning: Could not read file {file_path}: {e}")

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

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
        workers=1,
    )