import uuid

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel


# Shared properties
class UserBase(SQLModel):
    """Base model for user properties."""
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on creation
class UserCreate(UserBase):
    """Model for creating a new user."""
    password: str = Field(min_length=8, max_length=40)


class UserRegister(SQLModel):
    """Model for user registration via API."""
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=40)
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on update, all are optional
class UserUpdate(UserBase):
    """Model for updating a user's information."""
    email: EmailStr | None = Field(default=None, max_length=255)  # type: ignore
    password: str | None = Field(default=None, min_length=8, max_length=40)


class UserUpdateMe(SQLModel):
    """Model for a user updating their own profile."""
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword(SQLModel):
    """Model for updating a user's password."""
    current_password: str = Field(min_length=8, max_length=40)
    new_password: str = Field(min_length=8, max_length=40)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    """Represents a user in the database."""
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    items: list["Item"] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    """Public representation of a user, safe to return from API."""
    id: uuid.UUID


class UsersPublic(SQLModel):
    """Container for returning a list of public user models."""
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    """Base model for item properties."""
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=255)


# Properties to receive on item creation
class ItemCreate(ItemBase):
    """Model for creating a new item."""
    pass


# Properties to receive on item update
class ItemUpdate(ItemBase):
    """Model for updating an item's information."""
    title: str | None = Field(default=None, min_length=1, max_length=255)  # type: ignore


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    """Represents an item in the database."""
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User | None = Relationship(back_populates="items")


# Properties to return via API, id is always required
class ItemPublic(ItemBase):
    """Public representation of an item, safe to return from API."""
    id: uuid.UUID
    owner_id: uuid.UUID


class ItemsPublic(SQLModel):
    """Container for returning a list of public item models."""
    data: list[ItemPublic]
    count: int


# Generic message
class Message(SQLModel):
    """A generic message model for API responses."""
    message: str


# JSON payload containing access token
class Token(SQLModel):
    """Model for representing an access token response."""
    access_token: str
    token_type: str = "bearer"


# Contents of JWT token
class TokenPayload(SQLModel):
    """Model for the payload of a JWT token."""
    sub: str | None = None


class NewPassword(SQLModel):
    """Model for setting a new password using a reset token."""
    token: str
    new_password: str = Field(min_length=8, max_length=40)
