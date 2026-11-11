# Full-Stack Authentication & Multi-Tenant Content Management Platform

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0+-092E20?style=flat&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Django REST Framework](https://img.shields.io/badge/DRF-3.14+-red?style=flat)](https://www.django-rest-framework.org/)
[![SimpleJWT](https://img.shields.io/badge/Auth-SimpleJWT-orange?style=flat)](https://django-rest-framework-simplejwt.readthedocs.io/)
[![React](https://img.shields.io/badge/React-19.1+-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev/)
[![Axios](https://img.shields.io/badge/HTTP-Axios-5A29E4?style=flat&logo=axios&logoColor=white)](https://axios-http.com/)
[![Vite](https://img.shields.io/badge/Vite-7.1+-646CFF?style=flat&logo=vite&logoColor=white)](https://vitejs.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A production-ready full-stack web application demonstrating **secure JSON Web Token (JWT) authentication**, **cross-origin state management**, and **tenant-isolated data persistence**. The system combines a **Django REST Framework** API backend with a modern **React 19** single-page application, featuring automatic access-token injection via Axios interceptors, protected client routes, and strict database-level author ownership validation.

---

## Architectural Blueprint

The architecture isolates authentication concerns, session renewal, and database queries:

```mermaid
sequenceDiagram
    autonumber
    actor User as Client (React 19)
    participant Interceptor as Axios Interceptor
    participant Gateway as Django REST API
    participant JWT as SimpleJWT Provider
    participant DB as Relational Database

    User->>Gateway: POST /api/user/register (username, password)
    Gateway->>DB: Create User with Argon2/PBKDF2 Password Hash
    Gateway-->>User: 201 Created

    User->>JWT: POST /api/token (username, password)
    JWT-->>User: 200 OK (access_token, refresh_token)
    Note over User: Tokens cached in LocalStorage

    User->>Interceptor: Dispatches note CRUD request
    Interceptor->>Interceptor: Injects Bearer Authorization Header
    Interceptor->>Gateway: GET /api/notes/ or POST /api/notes/
    Gateway->>DB: Query filtered strictly to request.user (Tenant Isolation)
    DB-->>Gateway: User-Specific Records
    Gateway-->>User: 200 OK / 201 Created

    alt Access Token Expired (401 Unauthorized)
        Interceptor->>JWT: POST /api/token/refresh (refresh_token)
        JWT-->>Interceptor: 200 OK (fresh access_token)
        Interceptor->>Gateway: Re-executes original request with fresh token
        Gateway-->>User: 200 OK
    end
```

---

## Core Capabilities

### 1. Robust JWT Authentication Flow
- **Stateless Tokens:** Access tokens expire quickly for reduced exposure windows, while cryptographic refresh tokens allow seamless session renewal.
- **Axios Interceptor Middleware:** Automatically injects the `Authorization: Bearer <token>` header into every outgoing HTTP request.
- **Protected Routing:** Client-side route guards (`ProtectedRoute.jsx`) verify token presence and redirect unauthorized visitors to the login gate.

### 2. Multi-Tenant Data Isolation
- **Queryset Scoping:** In both `createNoteView` and `deleteNoteView`, `get_queryset()` strictly scopes operations to `Note.objects.filter(author=self.request.user)`.
- **Zero Cross-Tenant Leaks:** Users can never access, inspect, or delete records belonging to another tenant, even if knowledge of internal record IDs is obtained.
- **Automated Author Assignment:** When saving a new note, `perform_create()` injects `author=self.request.user` server-side, preventing client payload tampering.

### 3. Dual-Engine Database Flexibility
- **Zero-Configuration Local SQLite:** Defaults to local file-based SQLite storage for frictionless development and instant CI testing.
- **Cloud PostgreSQL Readiness:** Automatically binds to external managed PostgreSQL clusters (e.g. Aiven, AWS RDS, Supabase) when `USE_POSTGRES=True` and environment connection parameters are present.

---

## API Reference

| Endpoint | Method | Authentication | Payload / Parameters | Success Status | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `/api/user/register` | `POST` | Public | `{"username", "password"}` | `201 Created` | Registers a new user with encrypted password hashing. |
| `/api/token` | `POST` | Public | `{"username", "password"}` | `200 OK` | Issues access and refresh token pair upon credential verification. |
| `/api/token/refresh` | `POST` | Public | `{"refresh"}` | `200 OK` | Exchanges a valid refresh token for a fresh access token. |
| `/api/notes/` | `GET` | Bearer Token | None | `200 OK` | Retrieves all notes authored exclusively by the authenticated user. |
| `/api/notes/` | `POST` | Bearer Token | `{"title", "content"}` | `201 Created` | Creates a new note assigned to the authenticated user. |
| `/api/notes/delete/<int:pk>/` | `DELETE` | Bearer Token | URL Path Parameter `pk` | `204 No Content` | Deletes a note if and only if owned by the requesting user. |

---

## Repository Structure

```
django-react-project/
├── back/
│   └── myproject/
│       ├── manage.py
│       ├── .env.example              # Backend environment template
│       ├── myproject/                # Settings & root URL routing
│       │   ├── settings.py
│       │   ├── urls.py
│       │   └── wsgi.py
│       └── api/                      # App domain logic
│           ├── models.py             # Note entity schema
│           ├── serializers.py        # User & Note serializers
│           ├── views.py              # Auth & CRUD views
│           ├── urls.py               # Nested api endpoints
│           └── tests.py              # Automated test suite (8 tests)
└── front/
    └── my-react-app/
        ├── .env.example              # Frontend environment template
        ├── package.json
        ├── vite.config.js
        ├── tests/
        │   └── auth_and_routing.test.js # Client auth & payload tests
        └── src/
            ├── api.js                # Axios instance & interceptors
            ├── constants.js          # Storage token keys
            ├── ProtectedRoute.jsx    # Client route security guard
            ├── Home.jsx              # Notes workspace
            ├── login.jsx             # User login portal
            └── Register.jsx          # Account registration portal
```

---

## Quickstart & Local Setup

### 1. Prerequisites
- Python 3.10+
- Node.js 18+ and npm

### 2. Backend Setup & Testing

```bash
# Navigate to backend directory
cd back/myproject

# Initialize virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers

# Setup environment template
cp .env.example .env

# Apply migrations
python manage.py migrate

# Run automated backend test suite (8 test cases)
python manage.py test

# Launch backend server
python manage.py runserver 8000
```

### 3. Frontend Setup & Testing

```bash
# Navigate to frontend directory
cd ../../front/my-react-app

# Install dependencies
npm install

# Setup environment configuration
cp .env.example .env

# Run automated frontend test suite (4 test cases)
npm test

# Start development server
npm run dev
```

The React client will launch at `http://localhost:5173`, connecting directly to the Django API at `http://localhost:8000`.

---

## Automated Test Suites

### Backend Unit & Integration Tests (Django)

```bash
cd back/myproject
python manage.py test
```
```
Creating test database for alias 'default'...
Found 8 test(s).
System check identified no issues (0 silenced).
........
----------------------------------------------------------------------
Ran 8 tests in 14.75s

OK
Destroying test database for alias 'default'...
```

### Frontend Token & Payload Tests (Node Test Runner)

```bash
cd front/my-react-app
npm test
```
```
▶ Frontend Client - Auth Tokens & API Protocol
  ✔ Session storage keys conform to expected token identifiers
  ✔ Request interceptor injects Authorization Bearer header when token exists
  ✔ Request interceptor does not inject Bearer header when token is absent
  ✔ Note creation payload enforces non-empty title and content strings
✔ Frontend Client - Auth Tokens & API Protocol
ℹ tests 4
ℹ pass 4
ℹ fail 0
```

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

