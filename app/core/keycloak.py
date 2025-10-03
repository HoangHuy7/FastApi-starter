import logging
from typing import Any, Dict, Optional

from keycloak import KeycloakAdmin, KeycloakOpenID
from keycloak.exceptions import KeycloakAuthenticationError, KeycloakGetError

from app.core.config import settings

logger = logging.getLogger(__name__)


class KeycloakManager:
    """Manages interactions with a Keycloak server.

    This class provides a simplified interface for common Keycloak operations,
    including user authentication, user information retrieval, and user creation,
    by wrapping the `python-keycloak` library's OpenID and Admin clients.
    """
    def __init__(self) -> None:
        """Initializes the KeycloakManager.

        Sets up the Keycloak OpenID and Admin clients using configuration
        from the application settings. It handles potential errors during
        the admin client initialization.
        """
        self.server_url = settings.KEYCLOAK_SERVER_URL
        self.realm_name = settings.KEYCLOAK_REALM
        self.client_id = settings.KEYCLOAK_CLIENT_ID
        self.client_secret = settings.KEYCLOAK_CLIENT_SECRET
        self.admin_username = settings.KEYCLOAK_ADMIN_USERNAME
        self.admin_password = settings.KEYCLOAK_ADMIN_PASSWORD

        # Initialize Keycloak OpenID client
        self.keycloak_openid = KeycloakOpenID(
            server_url=self.server_url,
            client_id=self.client_id,
            realm_name=self.realm_name,
            client_secret_key=self.client_secret,
        )

        # Initialize Keycloak Admin client
        try:
            self.keycloak_admin = KeycloakAdmin(
                server_url=self.server_url,
                username=self.admin_username,
                password=self.admin_password,
                realm_name=self.realm_name,
                verify=True,
            )
        except Exception as e:
            logger.error(f"Failed to initialize Keycloak admin client: {e}")
            self.keycloak_admin = None

    def get_user_info(self, token: str) -> Optional[Dict[str, Any]]:
        """Retrieves user information from Keycloak using an access token.

        Args:
            token: The access token of the user.

        Returns:
            A dictionary containing the user's information if the token is valid,
            otherwise None.
        """
        try:
            user_info = self.keycloak_openid.userinfo(token)
            return user_info
        except KeycloakAuthenticationError as e:
            logger.error(f"Keycloak authentication error: {e}")
            return None
        except Exception as e:
            logger.error(f"Error getting user info from Keycloak: {e}")
            return None

    def authenticate_user(self, username: str, password: str) -> Optional[str]:
        """Authenticates a user with Keycloak and returns an access token.

        Args:
            username: The user's username.
            password: The user's password.

        Returns:
            The access token string if authentication is successful, otherwise None.
        """
        try:
            token = self.keycloak_openid.token(username, password)
            return token.get("access_token")
        except KeycloakAuthenticationError as e:
            logger.error(f"Keycloak authentication error: {e}")
            return None
        except Exception as e:
            logger.error(f"Error authenticating user with Keycloak: {e}")
            return None

    def create_user(self, username: str, email: str, password: str, first_name: str = "", last_name: str = "") -> bool:
        """Creates a new user in Keycloak.

        This operation requires admin privileges.

        Args:
            username: The username for the new user.
            email: The email address for the new user.
            password: The password for the new user.
            first_name: The user's first name (optional).
            last_name: The user's last name (optional).

        Returns:
            True if the user was created successfully, False otherwise.
        """
        if not self.keycloak_admin:
            logger.error("Keycloak admin client not initialized")
            return False

        try:
            user_id = self.keycloak_admin.create_user({
                "username": username,
                "email": email,
                "firstName": first_name,
                "lastName": last_name,
                "enabled": True,
                "credentials": [{
                    "type": "password",
                    "value": password,
                    "temporary": False,
                }]
            })
            return bool(user_id)
        except KeycloakGetError as e:
            logger.error(f"Keycloak get error: {e}")
            return False
        except Exception as e:
            logger.error(f"Error creating user in Keycloak: {e}")
            return False

    def get_user_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """Retrieves a user's details from Keycloak by their username.

        This operation requires admin privileges.

        Args:
            username: The username to search for.

        Returns:
            A dictionary containing the user's details if found, otherwise None.
        """
        if not self.keycloak_admin:
            logger.error("Keycloak admin client not initialized")
            return None

        try:
            users = self.keycloak_admin.get_users({"username": username})
            return users[0] if users else None
        except Exception as e:
            logger.error(f"Error getting user from Keycloak: {e}")
            return None


# Initialize Keycloak manager
keycloak_manager = KeycloakManager()