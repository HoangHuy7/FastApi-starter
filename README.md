# FastAPI Initializr

Welcome to your new FastAPI project! This project is designed to be a robust starting point for building modern, scalable, and production-ready web APIs with Python. Inspired by the convenience of Spring Initializr, it provides a clean project structure, essential features, and pre-configured tools to get you up and running in minutes.

## ✨ Features

*   **Modern Tech Stack**: Built with FastAPI, Pydantic, and SQLModel for a best-in-class developer experience.
*   **User Management**: Full authentication and authorization system out-of-the-box, including:
    *   User registration
    *   JWT-based login
    *   Password recovery
    *   Superuser creation
*   **Keycloak Integration**: User authentication and authorization through Keycloak 26+.
*   **Database Integration**: Comes with SQLModel for intuitive and powerful database interactions, configured for PostgreSQL.
*   **Asynchronous Support**: Fully async, from the database to the API endpoints.
*   **Email Notifications**: Pre-configured email sending for user actions like registration and password resets, with beautiful MJML templates.
*   **Dependency Management**: Uses `uv` for fast and reliable dependency management.
*   **Containerization**: Includes a `Dockerfile` and `docker-compose.yml` for easy containerization and deployment with PostgreSQL and Keycloak.
*   **Tooling**: Pre-configured with `ruff` for linting and `mypy` for static type checking.

## 🌳 Project Structure

<pre>
.
├── app/
│   ├── __init__.py
│   ├── crud.py
│   ├── main.py
│   ├── models.py
│   ├── utils.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py
│   │   ├── keycloak_deps.py
│   │   ├── keycloak_deps_global.py
│   │   ├── middleware.py
│   │   ├── main.py
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── users.py
│   │       ├── keycloak.py
│   │       └── utils.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── db.py
│   │   ├── keycloak.py
│   │   └── security.py
│   └── email-templates/
│       └── src/
│           ├── new_account.mjml
│           ├── reset_password.mjml
│           └── test_email.mjml
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── poetry.lock
├── pyproject.toml
├── README.md
├── README.vi.md
├── test_main.http
└── uv.lock
</pre>

## 🚀 Tech Stack

*   **Backend**: FastAPI, Uvicorn
*   **Database**: PostgreSQL, SQLModel
*   **Data Validation**: Pydantic
*   **Authentication**: Passlib (for password hashing), PyJWT (for JWT tokens), Keycloak (for SSO authentication)
*   **Email Templating**: Jinja2, MJML
*   **Dependency Management**: `uv`
*   **Containerization**: Docker, Docker Compose

## ⚙️ Setup and Configuration

### 1. Prerequisites

*   Python 3.10+
*   Docker and Docker Compose

### 2. Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/HoangHuy7/FastApiInitial.git
    cd FastAPIInitial
    ```

2.  **Create the environment file:**
    Copy the `.env.example` file to `.env` and update the variables with your configuration details (database credentials, secret keys, etc.).
    ```bash
    cp .env.example .env
    ```

3.  **Configure environment variables:**
    Open the `.env` file and update the following values (or keep defaults for quick start):
    ```env
    SECRET_KEY=your-secret-key-here  # Change to a secure random string
    FIRST_SUPERUSER=admin@example.com
    FIRST_SUPERUSER_PASSWORD=your-superuser-password
    POSTGRES_PASSWORD=your-database-password
    KEYCLOAK_CLIENT_SECRET=your-keycloak-client-secret
    ```

### 3. Running the Application with Docker Compose (Recommended)

To run the application along with a PostgreSQL database and Keycloak in Docker containers:

```bash
docker-compose up -d
```

This command will:
1. Start a PostgreSQL version 16 container
2. Start a Keycloak version 26+ container
3. Build and start the FastAPI application container
4. Automatically connect the application to the database and Keycloak

The API will be available at `http://localhost:8000`.
Keycloak will be available at `http://localhost:8080`.

To stop the containers:

```bash
docker-compose down
```

To remove the containers and database data:

```bash
docker-compose down -v
```

### 4. Accessing the Application

After running docker-compose:

1. Access the API documentation at: `http://localhost:8000/docs`
2. Access the API redoc at: `http://localhost:8000/redoc`
3. Access the Keycloak admin console at: `http://localhost:8080/admin`
   - Username: admin
   - Password: admin

### 5. Keycloak Configuration (First Time)

After Keycloak is running, you need to configure a few things:

1. Access the Keycloak admin console: `http://localhost:8080/admin`
2. Login with admin/admin credentials
3. Create a new client for your FastAPI application:
   - Select Realm (e.g., master)
   - Go to "Clients" menu -> "Create"
   - Client ID: `fastapi-client`
   - Client Protocol: `openid-connect`
   - Root URL: `http://localhost:8000`
4. Configure the client:
   - Access Type: `confidential`
   - Service Accounts Enabled: `on`
   - Authorization Enabled: `on`
   - Save
5. Get the client secret:
   - Go to the "Credentials" tab
   - Copy the "Secret" value
   - Update your `.env` file: `KEYCLOAK_CLIENT_SECRET=your-copied-secret`

#### Alternative: Import Client Configuration

Instead of manually creating the client, you can import the provided configuration:

1. Access the Keycloak admin console: `http://localhost:8080/admin`
2. Login with admin/admin credentials
3. Select the "master" realm
4. Go to "Clients" in the left menu
5. Click "Create" to create a new client
6. Click "Select file" in the "Import client" section
7. Choose the `fastapi-client.json` file from the project root
8. Click "Save"
9. The client is now configured with the secret: `MeWxbsMfy6gJMEIfzF1TeffpE0APi5r2`
10. Update your `.env` file: `KEYCLOAK_CLIENT_SECRET=MeWxbsMfy6gJMEIfzF1TeffpE0APi5r2`

### 6. Creating a Superuser (if needed)

If you need to manually create a superuser, you can run:

```bash
docker-compose exec web python -c "from app.core.db import init_db; from sqlmodel import Session; from app.core.db import engine; session = Session(engine); init_db(session)"
```

### 7. Manual Installation (Without Docker)

If you prefer to run the application without Docker:

#### Create a virtual environment and install dependencies:
It is highly recommended to use a virtual environment to manage project dependencies.

First, create the virtual environment:
```bash
python3 -m venv .venv
```

Next, activate it:
```bash
source .venv/bin/activate
```
*(On Windows, use `.venv\Scripts\activate`)*

Finally, install the dependencies using `uv`:
```bash
uv pip install .
```

#### Running the Application

*   **Development Mode:**
    For development, you can run the application with hot-reloading enabled:
    ```bash
    uvicorn app.main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

*   **Production (Docker):**
    To build and run the application using Docker:
    ```bash
    docker build -t my-fastapi-app .
    docker run -d -p 8000:8000 --env-file .env my-fastapi-app
    ```

### Build Docker Image

You can also build the Docker image separately using the following command:

```bash
docker build -t fastapi-initial .
```

This will create a Docker image named `fastapi-initial` based on the provided `Dockerfile`. You can then run this image using the `docker run` command as shown in the "Production (Docker)" section.

## Keycloak API

The project includes the following sample Keycloak endpoints:

### User Login

**Request:**
`POST /api/v1/keycloak/login`
```json
{
  "username": "user@example.com",
  "password": "a_strong_password"
}
```

**Response:**
```json
{
  "access_token": "your-keycloak-jwt-token",
  "token_type": "bearer"
}
```

### Get User Info

**Request:**
`GET /api/v1/keycloak/userinfo`
`Authorization: Bearer <your-keycloak-jwt-token>`

**Response:**
```json
{
  "sub": "user-id",
  "email": "user@example.com",
  "preferred_username": "username",
  // ... other fields from Keycloak
}
```

### Get Current User (Global Middleware)

**Request:**
`GET /api/v1/users/me`
`Authorization: Bearer <your-keycloak-jwt-token>`

**Response:**
```json
{
  "sub": "user-id",
  "email": "user@example.com",
  "preferred_username": "username",
  // ... other fields from Keycloak
}
```

**Usage Example:**
```bash
# First, obtain an access token
curl -X POST http://localhost:8000/api/v1/keycloak/login \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'

# Then use the token to get user info
curl -H "Authorization: Bearer your-access-token" http://localhost:8000/api/v1/users/me
```

### Create New User

**Request:**
`POST /api/v1/keycloak/users`
```json
{
  "username": "newuser",
  "email": "newuser@example.com",
  "password": "a_strong_password",
  "first_name": "New",
  "last_name": "User"
}
```

---

We hope you enjoy building with FastAPI Initializr. Happy coding! 🚀