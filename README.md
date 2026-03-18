# 🚀 PyServe: Production-Grade FastAPI Service

**PyServe** is a high-performance, asynchronous REST API service built with **FastAPI**. It showcases a modular, production-ready architecture designed for scalability, security, and observability.

---

## 🔥 Features at a Glance

- **🛡️ Advanced Authentication**:
  - JWT-based authentication (JOSE/JWT).
  - Dual-token flow: `access_token` (short-lived) + `refresh_token` (long-lived).
  - Password hashing with **Bcrypt**.
  - Token refresh and logout endpoints.
- **📦 Clean Architecture**:
  - **Decoupled Layers**: Models, Schemas, Routers, Services, and Middleware.
  - **Dependency Injection**: Modular dependency management for DB sessions and user auth.
- **⚡ Async Database (SQLAlchemy 2.0)**:
  - Fully asynchronous database operations with `aiosqlite`.
  - Relation-based storage (Users ↔ Items).
- **📈 Observability & Logging**:
  - **Structured Logging**: Request tracking with `Loguru`.
  - **Request Middleware**: Automatic timing and status code logging.
  - **Health & Metrics**: Built-in `/health` and `/metrics` observability.
- **🧪 Robust Testing**:
  - High coverage (77%+) with **Pytest**.
  - Async integration testing with `httpx`.
  - In-memory database testing fixtures.
- **🐳 DevOps Ready**:
  - **Dockerized**: Optimized `Dockerfile` and `docker-compose.yml`.
  - **CI/CD**: GitHub Actions workflow for automated testing and coverage.

---

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| **Web Framework** | [FastAPI](https://fastapi.tiangolo.com/) |
| **ASGI Server** | [Uvicorn](https://www.uvicorn.org/) |
| **Database ORM** | [SQLAlchemy 2.0](https://www.sqlalchemy.org/) (Async) |
| **Validation** | [Pydantic v2](https://docs.pydantic.dev/latest/) |
| **Auth** | [python-jose](https://github.com/mpdavis/python-jose), [passlib](https://passlib.readthedocs.io/) |
| **Logging** | [Loguru](https://github.com/Delgan/loguru) |
| **Testing** | [pytest](https://docs.pytest.org/en/latest/), [httpx](https://www.python-httpx.org/) |
| **Deployment** | [Docker](https://www.docker.com/), [Docker Compose](https://docs.docker.com/compose/) |

---

## 📂 File Structure

```bash
pyserve/
├── 📂 app/                     # Main Application Logic
│   ├── 📜 main.py              # App entry, middleware, and router registration
│   ├── 📜 config.py            # Global settings via Pydantic-Settings
│   ├── 📜 database.py          # Async Engine & Session management
│   ├── 📜 dependencies.py      # Auth and DB dependency providers
│   ├── 📂 models/              # SQLAlchemy Database Models
│   │   ├── 📜 user.py          # User representation
│   │   └── 📜 item.py          # Resource representation
│   ├── 📂 schemas/             # Pydantic Request/Response Models
│   │   ├── 📜 auth.py          # Login & Token validation
│   │   ├── 📜 user.py          # Profile serialization
│   │   └── 📜 item.py          # CRUD resource validation
│   ├── 📂 routers/             # Web API Endpoint Handlers
│   │   ├── 📜 auth.py          # Login/Register endpoints
│   │   ├── 📜 users.py         # Profile management
│   │   └── 📜 items.py         # Resource CRUD logic
│   ├── 📂 services/            # Business Logic Layer
│   │   ├── 📜 auth.py          # JWT & Hashing logic
│   │   └── 📜 items.py         # Core CRUD operations
│   └── 📂 middleware/          # Request Processing
│       └── 📜 logging.py       # Custom request logger
├── 📂 tests/                   # Async Integration Tests
├── 📂 data/                    # Persistent database storage
├── 📜 Dockerfile               # Container build instructions
├── 📜 docker-compose.yml       # Multi-container orchestration
├── 📜 requirements.txt         # Production dependencies
├── 📜 pyproject.toml           # Tool & Project configuration
└── 📜 .env.example             # Environment variable template
```

---

## 🚀 Quick Start

### 📋 Prerequisites
- Python 3.11+
- Virtual environment (recommended)
- Docker (optional)

### 💻 Local Installation
1.  **Clone and Navigate**:
    ```bash
    cd pyserve
    ```
2.  **Environment Setup**:
    ```bash
    cp .env.example .env
    # Edit .env with your specific secrets
    ```
3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run Server**:
    ```bash
    uvicorn app.main:app --reload
    ```
    - **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
    - **Redoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

### 🐳 Run with Docker
```bash
docker-compose up -d --build
```

---

## 📄 API Documentation

### 🛡️ Authentication
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| POST | `/api/v1/auth/register` | Create a new user account | No |
| POST | `/api/v1/auth/login` | Get Access/Refresh tokens | No |
| POST | `/api/v1/auth/refresh` | Use Refresh token for new Access token | No |
| POST | `/api/v1/auth/logout` | Invalidate current session (client-side) | No |

### 👤 User Profile
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| GET | `/api/v1/users/me` | Retrieve your own profile | Yes |
| PUT | `/api/v1/users/me` | Update profile information | Yes |
| DELETE | `/api/v1/users/me` | Permanently delete your account | Yes |

### 📦 Items (CRUD Demo)
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| GET | `/api/v1/items/` | List all items (limited to owner) | Yes |
| POST | `/api/v1/items/` | Create a new item | Yes |
| GET | `/api/v1/items/{id}`| Get a specific item by ID | Yes |
| PUT | `/api/v1/items/{id}`| Update an existing item | Yes |
| DELETE | `/api/v1/items/{id}`| Remove an item | Yes |

### 🔍 System
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| GET | `/health` | Live service health check | No |
| GET | `/metrics` | Basic service performance metrics | No |

---

## ⚙️ Environment Variables

| Variable | Description | Default |
|---|---|---|
| `PROJECT_NAME` | Display name for the API | `PyServe` |
| `DATABASE_URL` | SQLAlchemy Connection String | `sqlite+aiosqlite:///./data/pyserve.db` |
| `SECRET_KEY` | Secret used for JWT signing | (Must be 32+ chars) |
| `DEBUG` | Enable dev logging and tracebacks | `true` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime (minutes) | `30` |

---

## 🧪 Testing & Quality Assurance

PyServe uses **Pytest** with **Asyncio** and **Coverage.py**.

```bash
# Run tests with coverage summary
$env:PYTHONPATH="."; pytest tests/ -v --cov=app
```

Current test coverage: **77%**.
- Integration tests cover **Register → Login → Authorized CRUD → Logout** workflows.
- In-memory database ensures tests are fast and isolated.

---

## 🛠️ Development Workflow

PyServe follows a **Schema-First** development pattern:

1.  **Define the Schema**: Add your data models in `app/schemas/`.
2.  **Define the DB Model**: Update `app/models/` with SQLAlchemy definitions.
3.  **Implement Business Logic**: Create a service in `app/services/` to handle CRUD.
4.  **Register Router**: Add the router in `app/routers/` and register it in `app/main.py`.
5.  **Write Tests**: Add integration tests in `tests/` before deploying.

---

## ❌ Error Handling

All API errors follow a standard JSON interface:
```json
{
  "detail": "Error message description"
}
```
HTTP status codes are used meaningfully:
- `201 Created`: Resource successfully created.
- `401 Unauthorized`: Invalid or missing credentials.
- `403 Forbidden`: Authenticated but lacking permissions.
- `404 Not Found`: Resource does not exist.
- `422 Unprocessable Entity`: Validation failure (automatic via Pydantic).

---

## 📜 License
Published under the **MIT License**. Created by Antigravity AI.
