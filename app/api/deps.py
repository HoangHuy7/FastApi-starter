from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session, None, None]:
    """A dependency that provides a database session.

    This function is a generator that creates a new SQLAlchemy Session for each
    request that needs it, and ensures the session is closed after the request
    is finished.

    Yields:
        A new SQLAlchemy Session object.
    """
    with Session(engine) as session:
        yield session


# Type alias for a database session dependency
SessionDep = Annotated[Session, Depends(get_db)]

# Type alias for an OAuth2 token dependency
TokenDep = Annotated[str, Depends(reusable_oauth2)]

