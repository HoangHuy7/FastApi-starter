from datetime import datetime, timedelta, timezone
from typing import Any

import jwt
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


ALGORITHM = "HS256"



def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifies a plain password against its hashed version.

    Args:
        plain_password: The password in plain text.
        hashed_password: The hashed password stored in the database.

    Returns:
        True if the password matches the hash, False otherwise.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Hashes a plain password using the configured algorithm.

    Args:
        password: The password to hash.

    Returns:
        The resulting hashed password as a string.
    """
    return pwd_context.hash(password)
