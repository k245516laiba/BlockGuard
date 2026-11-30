
from fraud_detection import FraudDetector
from sample_data import generate_sample_transactions
from security import hash_account


def evaluate_performance():

    transactions = generate_sample_transactions()

    # Process transactions in chronological order
    transactions.sort(key=lambda x: x["timestamp"])

    detector = FraudDetector()

    TP = 0
    FP = 0
    TN = 0
    FN = 0

    for transaction in transactions:

        sender_hash = hash_account(transaction["sender"])

        alerts = detector.analyze(
            sender_hash,
            transaction["amount"],
            transaction["timestamp"]
        )

        predicted_fraud = len(alerts) > 0
        actual_fraud = transaction["is_fraud"]

        if actual_fraud and predicted_fraud:
            TP += 1

        elif not actual_fraud and predicted_fraud:
            FP += 1

        elif not actual_fraud and not predicted_fraud:
            TN += 1

        elif actual_fraud and not predicted_fraud:
            FN += 1

    precision = TP / (TP + FP) * 100 if TP + FP else 0
    recall = TP / (TP + FN) * 100 if TP + FN else 0
    false_positive_rate = FP / (FP + TN) * 100 if FP + TN else 0
    accuracy = (TP + TN) / (TP + TN + FP + FN) * 100

    print("\nBLOCKGUARD PERFORMANCE EVALUATION")
    print("=" * 45)

    print("Total Transactions:", len(transactions))

    print("\nCONFUSION MATRIX")
    print("-" * 30)
    print("True Positives (TP):", TP)
    print("False Positives (FP):", FP)
    print("True Negatives (TN):", TN)
    print("False Negatives (FN):", FN)

    print("\nPERFORMANCE METRICS")
    print("-" * 30)
    print(f"Precision: {precision:.2f}%")
    print(f"Recall: {recall:.2f}%")
    print(f"False Positive Rate: {false_positive_rate:.2f}%")
    print(f"Accuracy: {accuracy:.2f}%")

    print("=" * 45)


if __name__ == "__main__":
    evaluate_performance()

