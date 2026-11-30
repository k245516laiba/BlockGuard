
from datetime import datetime, timedelta, timezone

from fraud_detection import FraudDetector


def run_fraud_tests():

    passed = 0

    print("\nBLOCKGUARD FRAUD DETECTION TESTS")
    print("-" * 45)

    # TEST 1: High-value transaction

    detector = FraudDetector()

    now = datetime.now(timezone.utc)

    alerts = detector.analyze(
        "ACCOUNT_A",
        150000,
        now.isoformat()
    )

    if "High-value transaction detected" in alerts:
        print("High-value transaction: PASS")
        passed += 1
    else:
        print("High-value transaction: FAIL")

    # TEST 2: Normal transaction

    detector = FraudDetector()

    alerts = detector.analyze(
        "ACCOUNT_B",
        5000,
        now.isoformat()
    )

    if len(alerts) == 0:
        print("Normal transaction: PASS")
        passed += 1
    else:
        print("Normal transaction: FAIL")

    # TEST 3: Five transactions within 60 minutes

    detector = FraudDetector()

    alerts = []

    for i in range(5):
        transaction_time = now + timedelta(minutes=i * 5)

        alerts = detector.analyze(
            "ACCOUNT_C",
            5000,
            transaction_time.isoformat()
        )

    if any("Frequent transactions" in alert for alert in alerts):
        print("Frequent transactions: PASS")
        passed += 1
    else:
        print("Frequent transactions: FAIL")

    # TEST 4: Different accounts have separate histories

    detector = FraudDetector()

    for i in range(4):
        transaction_time = now + timedelta(minutes=i)

        detector.analyze(
            "ACCOUNT_D",
            5000,
            transaction_time.isoformat()
        )

    alerts = detector.analyze(
        "ACCOUNT_E",
        5000,
        (now + timedelta(minutes=5)).isoformat()
    )

    if len(alerts) == 0:
        print("Separate account histories: PASS")
        passed += 1
    else:
        print("Separate account histories: FAIL")

    print("-" * 45)
    print("Tests passed:", passed, "/ 4")


if __name__ == "__main__":
    run_fraud_tests()
