# FastAPI JWT Auth Demo

A simple registration and login REST API built using FastAPI, SQLite, and JSON Web Tokens (JWT).

## Features

- **User Registration**: Create a new account with a name, email, password, and role.
- **User Authentication**: Secure login endpoint that generates and returns a JWT access token.
- **Protected Routes**: Get the current authenticated user's profile (`/me`).
- **Role-Based Access Control (RBAC)**: Restrict access to certain endpoints based on user roles (e.g., an `/admin` route accessible only to users with the `admin` role).
- **Password Hashing**: Securely stores passwords using modern hashing algorithms.

## Technology Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: SQLite
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Authentication**: JWT (JSON Web Tokens) & Passlib

## Project Structure

The main logic resides within the `app` directory:

- `main.py`: Entry point for the FastAPI application. Defines the routes and API endpoints.
- `models.py`: SQLAlchemy database models (e.g., `User`).
- `schemas.py`: Pydantic models for request validation and response serialization.
- `database.py`: Database connection setup and session management.
- `dependencies.py`: FastAPI dependencies (e.g., getting the current user from the token).
- `security.py`: Utility functions for password hashing and JWT token generation/validation.

## Getting Started

### Prerequisites

- Python 3.8+

### Installation

1. Clone the repository and navigate into the project directory.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate        # macOS/Linux
   venv\Scripts\activate           # Windows
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up your environment variables:
   ```bash
   cp .env.example .env
   ```
   Then open `.env` and set a strong `SECRET_KEY`. You can generate one with:
   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

### Running the Application

Start the development server using Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, you can access:

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

## API Endpoints

- `GET /` : Root endpoint, returns a welcome message.
- `POST /register` : Register a new user. Expects `name`, `email`, `password`, and `role`.
- `POST /login` : Authenticate a user and receive a JWT access token.
- `GET /me` : (Protected) Retrieve the profile of the currently logged-in user. Requires a valid JWT token in the Authorization header.
- `GET /admin` : (Protected, Admin Only) Retrieve admin-specific information. Requires a valid JWT token and the `admin` role.
