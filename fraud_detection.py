
from datetime import datetime, timedelta


HIGH_VALUE_LIMIT = 100000
MAX_TRANSACTIONS = 5
TIME_WINDOW_MINUTES = 60


class FraudDetector:

    def __init__(self):
        self.transaction_history = {}

    def reset(self):
        self.transaction_history = {}

    def analyze(self, sender_hash, amount, timestamp):

        alerts = []

        if amount >= HIGH_VALUE_LIMIT:
            alerts.append(
                "High-value transaction detected"
            )

        transaction_time = datetime.fromisoformat(timestamp)

        if sender_hash not in self.transaction_history:
            self.transaction_history[sender_hash] = []

        self.transaction_history[sender_hash].append(
            transaction_time
        )

        cutoff_time = transaction_time - timedelta(
            minutes=TIME_WINDOW_MINUTES
        )

        recent_transactions = [
            time for time in self.transaction_history[sender_hash]
            if cutoff_time <= time <= transaction_time
        ]

        self.transaction_history[sender_hash] = recent_transactions

        if len(recent_transactions) >= MAX_TRANSACTIONS:
            alerts.append(
                "Frequent transactions detected within 60 minutes"
            )

        return alerts
