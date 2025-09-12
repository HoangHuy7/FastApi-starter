# FastAPI Initializr 🚀

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.114.2%2B-009485)](https://fastapi.tiangolo.com/)
[![Keycloak](https://img.shields.io/badge/Keycloak-26%2B-orange)](https://www.keycloak.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue)](https://www.docker.com/)

A production-ready, scalable boilerplate for building modern web APIs with Python. Kickstart your next project with an enterprise-grade architecture that includes authentication, database integration, and containerization out of the box.

## ✨ Key Features

- **🚀 Modern Stack**: FastAPI + SQLModel + Pydantic for high-performance APIs
- **🔐 Enterprise Authentication**: JWT-based auth with Keycloak SSO integration
- **🗄️ Database Ready**: PostgreSQL integration with SQLModel ORM
- **🐳 Containerized**: Docker & Docker Compose for easy deployment
- **📧 Email System**: Beautiful email templates with MJML
- **🛠️ Developer Tools**: Pre-configured with Ruff, MyPy, and more
- **🌐 API Documentation**: Interactive Swagger UI included
- **🔒 Security**: Best practices for password hashing, JWT tokens, and CORS

## 🎯 Quick Start

```bash
# Clone the repository
git clone https://github.com/HoangHuy7/FastApiInitial.git
cd FastAPIInitial

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your settings

# Start all services with Docker Compose
docker compose up -d
```

Your API will be available at `http://localhost:8000` with interactive documentation at `http://localhost:8000/docs`

## 🏗️ Architecture Overview

```
.
├── app/                 # Main application
│   ├── api/             # API routes and dependencies
│   ├── core/            # Configuration and security
│   ├── email-templates/ # MJML email templates
│   └── ...              # Models, CRUD operations, utilities
├── docker-compose.yml   # Service orchestration
└── Dockerfile           # Application container
```

## 🛠️ Tech Stack

| Component        | Technology          |
|------------------|---------------------|
| **Framework**    | FastAPI             |
| **Database**     | PostgreSQL          |
| **ORM**          | SQLModel            |
| **Validation**   | Pydantic            |
| **Auth**         | Keycloak + JWT      |
| **Deployment**   | Docker + Compose    |
| **Dependencies** | uv (ultra-fast pip) |

## 📚 Documentation

Interactive API documentation is available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔧 Services

When running with Docker Compose, the following services are started:

- **FastAPI App**: `http://localhost:8000`
- **PostgreSQL DB**: `localhost:5432`
- **Keycloak**: `http://localhost:8080`

## 🚀 Deployment

### With Docker (Recommended)

```bash
# Build and start all services
docker compose up -d

# Stop services
docker compose down

# Clean start (removes data)
docker compose down -v && docker compose up -d
```

### For Local Development/Debugging

A simplified `docker-compose.dev.yml` file is provided for local development without Keycloak:

```bash
# Build and start services for development
docker compose -f docker-compose.dev.yml up -d

# Stop development services
docker compose -f docker-compose.dev.yml down

# Clean start (removes data)
docker compose -f docker-compose.dev.yml down -v && docker compose -f docker-compose.dev.yml up -d
```

### Manual Installation

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
uv pip install .

# Run development server
uvicorn app.main:app --reload
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🧡 Donate

If you find this project helpful, you can buy the author a coffee to show your support!

<a href="https://www.buymeacoffee.com" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" style="height: 60px !important;width: 217px !important;" ></a>

<p align="center"><img src="/imgs/momo.jpeg" alt="Momo QR Code" width="500"></p>

---

<p align="center">Made with ❤️ | Ready for production deployment</p>
