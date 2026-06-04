Project: PaySecure

Activate venv:
source venv/bin/activate

Start PostgreSQL:
docker start paysecure-postgres

Run API:
uvicorn main:app --reload

Swagger:
http://localhost:8000/docs
Day 2 Completed

✓ GitHub Repository Created
✓ Jenkins Installed in Docker
✓ Jenkins Pipeline Created
✓ Jenkins Connected to GitHub
✓ Jenkins Built Docker Image

Image:
paysecure-api:jenkins-build

Status:
CI Pipeline Successful
