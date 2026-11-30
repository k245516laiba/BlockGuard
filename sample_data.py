
import random
import uuid

from datetime import datetime, timedelta, timezone


def generate_sample_transactions():

    transactions = []

    now = datetime.now(timezone.utc)

    # 100 normal transactions
    for i in range(100):

        transactions.append({
            "id": str(uuid.uuid4())[:8],
            "sender": f"NORMAL_ACCOUNT_{i}",
            "receiver": f"RECEIVER_{i}",
            "amount": random.randint(500, 50000),
            "timestamp": (
                now - timedelta(minutes=200 - i)
            ).isoformat(),
            "is_fraud": False
        })

    # 10 high-value fraudulent transactions
    for i in range(10):

        transactions.append({
            "id": str(uuid.uuid4())[:8],
            "sender": f"HIGH_ACCOUNT_{i}",
            "receiver": f"HIGH_RECEIVER_{i}",
            "amount": random.randint(120000, 300000),
            "timestamp": (
                now - timedelta(minutes=30 - i)
            ).isoformat(),
            "is_fraud": True
        })

    # 10 rapid transactions from the same account
    for i in range(10):

        transactions.append({
            "id": str(uuid.uuid4())[:8],
            "sender": "RAPID_ACCOUNT_001",
            "receiver": f"RAPID_RECEIVER_{i}",
            "amount": random.randint(1000, 10000),
            "timestamp": (
                now - timedelta(minutes=(9 - i) * 2)
            ).isoformat(),
            "is_fraud": True
        })

    return transactions
