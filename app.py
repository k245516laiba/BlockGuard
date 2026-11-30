
from flask import Flask, render_template, jsonify, request
from datetime import datetime, timezone
from copy import deepcopy
import uuid

from blockchain import Blockchain
from fraud_detection import FraudDetector
from security import hash_account
from sample_data import generate_sample_transactions


app = Flask(__name__)

blockchain = Blockchain()
fraud_detector = FraudDetector()

alerts = []
fraud_registry = {}


def get_all_transactions():
    transactions = []

    for block in blockchain.blocks:
        transactions.extend(block["transactions"])

    return transactions


def process_transaction(data):
    sender_hash = hash_account(data["sender"])
    receiver_hash = hash_account(data["receiver"])

    amount = float(data["amount"])
    timestamp = data.get(
        "timestamp",
        datetime.now(timezone.utc).isoformat()
    )

    bank = data.get("bank", "Bank-A")

    reasons = fraud_detector.analyze(
        sender_hash,
        amount,
        timestamp
    )

    transaction = {
        "id": data.get("id", str(uuid.uuid4())[:8]),
        "bank": bank,
        "sender_hash": sender_hash,
        "receiver_hash": receiver_hash,
        "amount": amount,
        "timestamp": timestamp,
        "status": "FRAUD" if reasons else "NORMAL",
        "reasons": reasons
    }

    blockchain.add_block(transaction)

    if reasons:
        alert = {
            "transaction_id": transaction["id"],
            "account_hash": sender_hash,
            "amount": amount,
            "timestamp": timestamp,
            "reasons": reasons,
            "bank": bank
        }

        alerts.append(alert)

        fraud_registry[sender_hash] = {
            "account_hash": sender_hash,
            "last_flagged": timestamp,
            "reasons": reasons,
            "bank": bank
        }

    return transaction


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/summary")
def summary():
    transactions = get_all_transactions()

    return jsonify({
        "total_transactions": len(transactions),
        "fraud_transactions": sum(
            1 for tx in transactions
            if tx["status"] == "FRAUD"
        ),
        "normal_transactions": sum(
            1 for tx in transactions
            if tx["status"] == "NORMAL"
        ),
        "total_blocks": len(blockchain.blocks),
        "validators": len(blockchain.validators),
        "integrity": blockchain.validate_chain()
    })


@app.route("/api/transactions")
def transactions():
    return jsonify(get_all_transactions()[::-1])


@app.route("/api/alerts")
def get_alerts():
    return jsonify(alerts[::-1])


@app.route("/api/registry")
def registry():
    return jsonify(list(fraud_registry.values()))


@app.route("/api/registry/check", methods=["POST"])
def check_registry():
    data = request.get_json(silent=True) or {}

    account = str(data.get("account", "")).strip()
    bank = str(data.get("bank", "Bank-A")).strip()

    allowed_banks = ["Bank-A", "Bank-B", "Bank-C"]

    if not account:
        return jsonify({
            "error": "Enter an account number"
        }), 400

    if bank not in allowed_banks:
        return jsonify({
            "error": "Invalid bank selected"
        }), 400

    account_hash = hash_account(account)

    if account_hash in fraud_registry:
        return jsonify({
            "found": True,
            "message": "Account found in fraud registry",
            "record": fraud_registry[account_hash],
            "checked_by": bank
        })

    return jsonify({
        "found": False,
        "message": "Account not found in fraud registry",
        "checked_by": bank
    })


@app.route("/api/blocks")
def blocks():
    return jsonify(blockchain.blocks[::-1])


@app.route("/api/submit", methods=["POST"])
def submit_transaction():
    data = request.get_json(silent=True) or {}

    sender = str(data.get("sender", "")).strip()
    receiver = str(data.get("receiver", "")).strip()
    bank = str(data.get("bank", "Bank-A")).strip()

    allowed_banks = ["Bank-A", "Bank-B", "Bank-C"]

    if bank not in allowed_banks:
        return jsonify({"error": "Invalid bank selected"}), 400

    try:
        amount = float(data.get("amount", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Enter a valid amount"}), 400

    if not sender or not receiver:
        return jsonify({
            "error": "Enter sender and receiver accounts"
        }), 400

    if amount <= 0:
        return jsonify({
            "error": "Amount must be greater than zero"
        }), 400

    transaction = process_transaction({
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "bank": bank
    })

    return jsonify({
        "message": "Transaction recorded successfully",
        "transaction": transaction
    })


@app.route("/api/load-samples", methods=["POST"])
def load_samples():
    global blockchain, fraud_detector

    blockchain = Blockchain()
    fraud_detector = FraudDetector()

    alerts.clear()
    fraud_registry.clear()

    sample_transactions = generate_sample_transactions()

    for transaction in sample_transactions:
        process_transaction(transaction)

    return jsonify({
        "message": "120 sample transactions loaded",
        "total": len(get_all_transactions())
    })


@app.route("/api/tamper-test", methods=["POST"])
def tamper_test():
    test_blocks = deepcopy(blockchain.blocks)

    if len(test_blocks) > 1:
        test_blocks[1]["transactions"][0]["amount"] += 1000

    tampered_valid = blockchain.validate_chain(test_blocks)

    return jsonify({
        "tampered_chain_valid": tampered_valid,
        "actual_chain_valid": blockchain.validate_chain()
    })


if __name__ == "__main__":
    app.run(debug=True)
