# Python Task Manager – DevOps CI/CD Project

A FastAPI CRUD application packaged with Docker and automated using GitHub Actions.

## Features

- Create, list, retrieve, update, and delete tasks
- SQLite database stored in a Docker volume
- Health-check endpoint at `/health`
- Automated API tests with Pytest
- Docker image build and publish to Docker Hub
- Optional automatic deployment trigger for Render

## Project structure

```text
python-task-manager-devops/
├── app/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_api.py
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── render.yaml
├── requirements.txt
└── README.md
```

## 1. Run locally

Python 3.12 is recommended.

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Install packages and start the API:
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

## 2. Run tests

```bash
pytest -v
```

## 3. Run with Docker

```bash
docker build -t python-task-manager .
docker run --rm -p 8000:8000 -v task_data:/data python-task-manager
```

Or use Docker Compose:
```bash
docker compose up --build -d
docker compose logs -f
docker compose down
```

The named volume `task_data` keeps SQLite data when the container is recreated. `docker compose down -v` also deletes that volume and its data.

## 4. Push to GitHub

Create an empty GitHub repository, then run:

```bash
git init
git add .
git commit -m "Initial Task Manager DevOps project"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/python-task-manager-devops.git
git push -u origin main
```

GitHub Actions runs the test job on pushes and pull requests to `main`. On a push to `main`, successful tests unlock the Docker publish and deployment jobs.

## 5. Configure Docker Hub publishing

1. Create a Docker Hub repository named `python-task-manager`.
2. Create a Docker Hub access token.
3. In GitHub, open **Settings → Secrets and variables → Actions → New repository secret**.
4. Add:
   - `DOCKERHUB_USERNAME` = your Docker Hub username
   - `DOCKERHUB_TOKEN` = the Docker Hub access token

Push a commit to `main`. The workflow will build and publish:
- `YOUR_DOCKERHUB_USERNAME/python-task-manager:latest`
- `YOUR_DOCKERHUB_USERNAME/python-task-manager:<commit-sha>`

## 6. Configure automatic Render deployment (optional)

The included workflow triggers a Render deploy hook after Docker publishing.

1. Create a Render Web Service using the Docker image from your Docker Hub repository.
2. Set its image to `docker.io/YOUR_DOCKERHUB_USERNAME/python-task-manager:latest`.
3. Configure a persistent disk mounted at `/data` so SQLite data survives redeployments.
4. Set `DB_PATH=/data/tasks.db` in the service environment.
5. In Render, create/copy the deploy hook URL.
6. Add it in GitHub Actions secrets as `RENDER_DEPLOY_HOOK`.

The `render.yaml` is a starter blueprint; replace the Docker Hub username before using it. Render plan availability and persistent-disk support depend on the current plan. For a public deployment, verify these options in your Render dashboard.

If you do not configure the Render secret, the deploy job safely skips deployment. CI tests and Docker publishing can still run.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | List all tasks |
| GET | `/tasks/{id}` | Get one task |
| PATCH | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## CI/CD concepts demonstrated

- **Continuous Integration:** GitHub Actions installs dependencies and runs tests.
- **Build automation:** Docker Buildx builds the container image.
- **Artifact publishing:** The image is pushed to Docker Hub with `latest` and commit-SHA tags.
- **Continuous Deployment:** A successful image publish triggers Render deployment.
- **Secrets management:** Credentials are stored in GitHub repository secrets, not source code.

## Troubleshooting

- Docker daemon errors: open Docker Desktop and wait until the engine is running.
- Docker Hub login failure: check the username and access token secrets.
- Tests fail locally: activate the virtual environment and run `pip install -r requirements.txt`.
- Render deploy fails: verify the deploy hook secret, image visibility, and persistent disk configuration.
