# Laundry App

## Project Overview

Welcome to the Laundry App! This application provides a comprehensive backend solution for managing laundry services. It includes features for user management, order processing, and supports multiple languages (Internationalization - I18n) for a localized user experience.

The application is built with a focus on Clean Code principles, MVC architecture, and is production-ready with Docker and Kubernetes configurations.

## Features

- **User Management**: Registration, authentication (JWT), and role-based access control (Admin/User).
- **Order Management**: Create, update, and track laundry orders.
- **Internationalization (I18n)**: 
  - Dynamic language support based on `Accept-Language` header.
  - Currently supports English (`en`) and Hindi (`hi`).
  - All API responses and error messages are localized.
- **Clean Architecture**: Follows MVC (Model-View-Controller) pattern with Service Layer.
- **Scalable**: Dockerized and Kubernetes-ready.
- **Robust Error Handling**: Centralized exception handling with localized messages.

## Technology Stack

- **Language**: Python 3.11
- **Framework**: FastAPI
- **Database**: PostgreSQL (via SQLAlchemy ORM)
- **Containerization**: Docker
- **Orchestration**: Kubernetes

## Project Structure

The project follows a modular structure:

```
backend/
├── app/
│   ├── api/            # API routing and dependencies
│   ├── controllers/    # Business logic controllers (MVC)
│   ├── core/           # Core configuration, security, and utilities
│   ├── locales/        # Translation JSON files (en.json, hi.json)
│   ├── models/         # Database models (SQLAlchemy)
│   ├── schemas/        # Pydantic schemas for request/response validation
│   ├── services/       # Service layer for data access and business rules
│   └── main.py         # Application entry point
├── k8s/                # Kubernetes manifests
├── tests/              # Unit and integration tests
├── Dockerfile          # Docker configuration
└── requirements.txt    # Python dependencies
```

## Prerequisites

- **Python 3.11+**
- **Docker** (optional, for containerized run)
- **Kubernetes / Minikube** (optional, for cluster deployment)
- **PostgreSQL** (local or containerized)

## Installation & Local Setup

1.  **Clone the Repository**

    ```bash
    git clone https://github.com/your-repo/laundry-app.git
    cd laundry-app
    ```

2.  **Create Virtual Environment**

    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install Dependencies**

    ```bash
    cd backend
    pip install -r requirements.txt
    ```

4.  **Environment Configuration**

    The application uses `backend/app/core/config.py` for default settings. You can create a `.env` file in the `backend` directory to override defaults (e.g., `DATABASE_URL`).

5.  **Run the Application**

    ```bash
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    ```

    The API will be available at `http://localhost:8000`.
    Swagger UI documentation: `http://localhost:8000/docs`.

## Running with Docker

1.  **Build the Image**

    ```bash
    cd backend
    docker build -t laundry-backend .
    ```

2.  **Run the Container**

    ```bash
    docker run -d -p 8000:8000 --name laundry-app laundry-backend
    ```

## deployment on Kubernetes

1.  **Apply Manifests**

    ```bash
    kubectl apply -f backend/k8s/
    ```

2.  **Verify Deployment**

    ```bash
    kubectl get pods
    kubectl get services
    ```

## Internationalization (I18n)

To receive responses in a specific language, send the `Accept-Language` header with your request:

- **English (Default)**: `Accept-Language: en`
- **Hindi**: `Accept-Language: hi`

Example:
```bash
curl -X GET "http://localhost:8000/" -H "Accept-Language: hi"
```
Response:
```json
{
  "message": "लॉन्ड्री ऐप में आपका स्वागत है",
  "locale": "hi"
}
```

## Testing

Run the test suite using `pytest`:

```bash
cd backend
pytest
```

## Contributing

1.  Fork the repository.
2.  Create your feature branch (`git checkout -b feature/AmazingFeature`).
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4.  Push to the branch (`git push origin feature/AmazingFeature`).
5.  Open a Pull Request.

---
**Note**: Ensure adherence to Clean Code principles and include Docstrings for all new modules.
