from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
import os

app = FastAPI()

conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "postgres"),
    database=os.getenv("DB_NAME", "paysecure"),
    user=os.getenv("DB_USER", "admin"),
    password=os.getenv("DB_PASSWORD", "admin123")
)

class Payment(BaseModel):
    customer_name: str
    amount: float

@app.get("/")
def home():
    return {"message": "PaySecure Running Successfully"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/payment")
def create_payment(payment: Payment):

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO payments (customer_name, amount)
        VALUES (%s, %s)
        """,
        (payment.customer_name, payment.amount)
    )

    conn.commit()

    cur.close()

    return {
        "message": "Payment Stored In PostgreSQL"
    }

@app.get("/payments")
def get_payments():

    cur = conn.cursor()

    cur.execute(
        """
        SELECT id, customer_name, amount
        FROM payments
        ORDER BY id
        """
    )

    rows = cur.fetchall()

    cur.close()

    result = []

    for row in rows:
        result.append(
            {
                "id": row[0],
                "customer_name": row[1],
                "amount": float(row[2])
            }
        )

    return result
