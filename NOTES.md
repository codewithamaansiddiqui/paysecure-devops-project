Project: PaySecure

Activate venv:
source venv/bin/activate

Start PostgreSQL:
docker start paysecure-postgres

Run API:
uvicorn main:app --reload

Swagger:
http://localhost:8000/docs
