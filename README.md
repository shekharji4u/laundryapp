# Laundry App Backend

Welcome to the Laundry App backend! This application provides a comprehensive backend API for managing laundry services. It includes features for user administration, order processing, and supports multiple languages (Internationalization - I18n) for localized user experiences.

The application is built with Clean Architecture principles (MVC pattern), heavily relies on Service and Controller layers, and is production-ready with Docker and Kubernetes configurations.

## Features

- **User Management**: Registration, JWT Authentication, and Role-Based Access Control (Admin/User).
- **Order Management**: Create, update, and track laundry orders.
- **Internationalization (I18n)**:
  - Dynamic language support based on the `Accept-Language` header.
  - Currently supports English (`en`) and Hindi (`hi`).
  - All API responses and error messages are localized.
- **Clean Architecture**: Follows MVC (Model-View-Controller).
- **Scalable**: Fully Dockerized and Kubernetes-ready.
- **Robust Error Handling**: Centralized exception handling with localized messages.

## Technology Stack

- **Language / Framework**: Python 3.11 with FastAPI
- **Database**: PostgreSQL (via SQLAlchemy ORM)
- **Containerization**: Docker & Docker Compose
- **Orchestration**: Kubernetes

---

## 🚀 Step-by-Step Guide: How to Run the Project

There are two main ways to run this project: using **Docker Compose** (recommended and easiest) or doing a **Local Setup**. Choose the method that best fits your workflow.

### Method 1: Running with Docker Compose (Recommended)

This method packages the backend application and the PostgreSQL database in containers. You don't need to install Python or a database on your host system.

**Prerequisites:**
- Docker Desktop or Docker Engine installed on your system.
  - **Windows Users:** If you see the error `'docker' is not recognized as an internal or external command`, it means Docker Desktop is either not installed or not added to your system `PATH`. Download and install [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/), restart your computer, and try again.
- Docker Compose installed.

**Steps:**
1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/your-repo/laundry-app.git
   ```
2. **Navigate to the project root directory:**
   ```bash
   cd laundry-app
   ```
3. **Start the services using Docker Compose:**
   ```bash
   docker-compose up -d --build
   ```
   *(This will build the backend image and start both the database and backend containers in detached mode. The database URL and configurations are already mapped in the `docker-compose.yml` file).*
4. **Verify running containers:**
   ```bash
   docker-compose ps
   ```
5. **Access the API Documentation:**
   Open your browser and navigate to:
   - **Swagger UI:** `http://localhost:8000/docs`
   - **ReDoc:** `http://localhost:8000/redoc`
6. **Shut down services (when done):**
   To stop and remove containers, run:
   ```bash
   docker-compose down
   ```

---

### Method 2: Local Setup (For Development)

If you wish to run the FastAPI app locally on your host machine for active development or debugging.

**Prerequisites:**
- Python 3.11+
- A running instance of PostgreSQL (You can run a PostgreSQL Docker container just for the DB, or install it locally).

**Steps:**
1. **Navigate to the backend directory:**
   ```bash
   cd laundry-app/backend
   ```
2. **Create and Activate a Virtual Environment:**
   *For Windows:*
   ```bat
   python -m venv venv
   .\venv\Scripts\activate
   ```
   *For Linux/Mac:*
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration:**
   Create a `.env` file in the `backend` directory. You can copy the contents from `.env.development` or `.env.test`.
   ```bash
   cp .env.development .env
   ```
   *Make sure your local PostgreSQL database URL matches what is inside `.env` (e.g., `postgresql://postgres:postgres@localhost:5432/laundry_db`). Make sure you create the `laundry_db` database in your PostgreSQL instance.*

5. **Initialize Database Tables and Initial Data:**
   Run the initial data script to generate tables and seed required data.
   ```bash
   python -m app.initial_data
   ```

6. **Start the Development Server:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

7. **Access the Application:**
   Navigate to `http://localhost:8000/docs` to see the API endpoints.

---

### Method 3: Running via Standalone Docker (Alternative to Compose)

If you want to build and run the FastAPI container manually without `docker-compose`.

1. **Build the Docker image:**
   ```bash
   docker build -t laundry-app-backend ./backend
   ```
2. **Run the Docker container:**
   ```bash
   docker run -d -p 8000:8000 --name laundry-backend --env-file backend/.env laundry-app-backend
   ```
   *(Note: For this to work fully, ensure your `.env` specifies a `DATABASE_URL` and `REDIS_URL` that are accessible from inside this new container, such as a remote database or host network database).*

---

## 🌍 Testing Internationalization (I18n)

To receive responses in a specific language, send the `Accept-Language` header with your API request.

- **English (Default):** `Accept-Language: en`
- **Hindi:** `Accept-Language: hi`

**Example cURL request (English):**
```bash
curl -X GET "http://localhost:8000/" -H "Accept-Language: en"
```

**Example cURL request (Hindi):**
```bash
curl -X GET "http://localhost:8000/" -H "Accept-Language: hi"
```

## ☸️ Kubernetes Deployment

If you want to deploy this app to a Minikube or cloud Kubernetes cluster:

1. Guarantee your terminal context is set back to the project root.
2. Apply the manifests:
   ```bash
   kubectl apply -f backend/k8s/
   ```
3. Verify the deployment:
   ```bash
   kubectl get pods
   kubectl get services
   ```

## 🧪 Testing

To run the unit and integration tests, verify you are inside the `backend` directory, have the `.env.test` correctly configured with a test database, and execute:
```bash
pytest
```

## 🤝 Contributing
1. Fork the repository.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

**Note:** Ensure adherence to Clean Architecture principles, MVC separation of concerns, and include unit tests for all new controllers and services.
