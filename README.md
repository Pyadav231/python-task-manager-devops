# 🚀 Python Task Manager – DevOps CI/CD Pipeline

A Python-based Task Manager REST API built using **FastAPI**, containerized with **Docker**, and automated using **GitHub Actions CI/CD**. The application is deployed on **Render**, with Docker images published to Docker Hub.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?logo=githubactions)
![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest)
![Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?logo=render)

---

## 📌 Project Overview

This project demonstrates how to build, test, containerize, and deploy a Python application using modern DevOps practices.

Whenever code is pushed to the `main` branch, GitHub Actions automatically:

1. Checks out the source code.
2. Sets up the Python environment.
3. Installs project dependencies.
4. Runs automated tests using Pytest.
5. Builds a Docker image.
6. Pushes the image to Docker Hub.
7. Triggers deployment on Render.

The deployment process runs only after successful testing and Docker image publishing.

## 🏗️ Architecture

```text
       Developer
           |
           v
      GitHub Push
           |
           v
    GitHub Actions
           |
           v
   Install Dependencies
           |
           v
    Run Pytest Tests
           |
       Tests Pass?
           |
           v
     Build Docker Image
           |
           v
       Docker Hub
           |
           v
      Render Deploy
           |
           v
    Live FastAPI App
```

## ✨ Features

- RESTful API built with FastAPI.
- Create, read, update, and delete tasks.
- SQLite database integration.
- Automated testing using Pytest.
- Docker image creation and containerization.
- Docker Compose for container management.
- Automated CI/CD using GitHub Actions.
- Docker image publishing to Docker Hub.
- Cloud deployment using Render.
- Health check endpoint for application monitoring.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend programming |
| FastAPI | REST API development |
| SQLite | Database |
| Pytest | Automated testing |
| Docker | Containerization |
| Docker Compose | Container orchestration |
| Git & GitHub | Version control |
| GitHub Actions | CI/CD automation |
| Docker Hub | Image registry |
| Render | Cloud deployment |

## 📂 Project Structure

```text
python-task-manager-devops/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── requirements.txt
├── render.yaml
└── README.md
```

## ⚙️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/python-task-manager-devops.git

cd python-task-manager-devops
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
uvicorn app.main:app --reload
```

Open in browser:

- API Documentation: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

## 🐳 Docker Setup

### Build Docker Image

```bash
docker build -t python-task-manager .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 -v task_data:/data python-task-manager
```

### Using Docker Compose

```bash
docker compose up --build -d
```

Check running containers:

```bash
docker compose ps
```

Stop containers:

```bash
docker compose down
```

The named Docker volume ensures that SQLite database data persists when the container is recreated.

## 🧪 Automated Testing

This project uses Pytest to verify API functionality.

Run tests locally:

```bash
pytest -v
```

Test coverage includes:

- Health check endpoint.
- Creating and listing tasks.
- Updating tasks.
- Deleting tasks.
- Handling missing tasks.
- Input validation.

## 🔄 CI/CD Pipeline – GitHub Actions

The CI/CD workflow is configured in:

`.github/workflows/ci-cd.yml`

### Continuous Integration (CI)

- Automatically triggered on pushes and pull requests to `main`.
- Installs Python dependencies.
- Executes automated tests.
- Prevents deployment when tests fail.

### Continuous Deployment (CD)

After successful testing:

- Builds the Docker image.
- Publishes the image to Docker Hub.
- Tags images using `latest` and Git commit SHA.
- Triggers Render deployment.

### GitHub Secrets Configuration

The following secrets are configured in GitHub:

| Secret | Description |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |
| `RENDER_DEPLOY_HOOK` | Render deployment hook URL |

Secrets are stored securely in GitHub repository settings and are not exposed in the source code.

## 🌐 Deployment

The application is deployed using Render.

**Live Application:** [Add Your Render URL Here]

**API Documentation:** [Add Your Render URL Here]/docs

**Health Check:** [Add Your Render URL Here]/health

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check application health |
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{id}` | Retrieve a specific task |
| PATCH | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## 📚 Key DevOps Concepts Learned

Through this project, I gained practical experience with:

- Continuous Integration and Continuous Deployment.
- GitHub Actions workflow automation.
- Docker images and containers.
- Dockerfile creation and optimization.
- Docker Compose.
- Docker volumes and persistent storage.
- Automated testing and CI pipeline validation.
- Docker Hub image publishing.
- GitHub Secrets management.
- Cloud application deployment.
- Application health checks and deployment logs.

## 🚀 Future Improvements

- Add PostgreSQL database integration.
- Implement authentication and authorization.
- Add code coverage reporting.
- Integrate application monitoring.
- Add deployment notifications.
- Implement Kubernetes-based deployment.

## 👨‍💻 Author

**Pawan Kumar Yadav**

- GitHub: [@Pyadav231](https://github.com/Pyadav231)
- LinkedIn: [https://www.linkedin.com/in/pawankydv23]

---

⭐ If you find this project useful, consider giving it a star!

