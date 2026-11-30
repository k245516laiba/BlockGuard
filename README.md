# BlockGuard
Blockchain-Based Fraud Detection System
BlockGuard – Blockchain-Based Fraud Detection System

1. Introduction

BlockGuard is a blockchain-based fraud detection system developed using Python. It helps identify suspicious financial transactions and provides a secure way to store transaction records.

The system uses blockchain technology, digital signatures, hashing, and rule-based fraud detection to improve transaction security.

2. Main Features

Transaction Management: Allows users to enter financial transactions.

Fraud Detection: Detects high-value transactions of PKR 100,000 or more.

Frequent Transaction Detection: Identifies 5 or more transactions from the same sender within 60 minutes.

Blockchain Security: Uses SHA-256 hashing and Merkle roots to protect transaction records.

Digital Signatures: Uses Ed25519 digital signatures for verification.

Bank Account Verification: Allows simulated banks to check the shared fraud registry.

Blockchain Explorer: Displays blockchain blocks and transaction information.

Performance Evaluation: Tests the fraud detection system using sample transactions.

3. Technologies Used

Python

Flask

HTML

CSS

JavaScript

SHA-256

Ed25519 Digital Signatures

4. Project Structure

BlockGuard/
│
├── app.py
├── blockchain.py
├── fraud_detection.py
├── security.py
├── sample_data.py
├── evaluate_performance.py
├── test_blockchain.py
├── test_fraud_detection.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js

5. Installation and Setup

Step 1: Download the Project

Download the repository from GitHub and extract the ZIP file.

Step 2: Open the Project Folder

Open the extracted BlockGuard folder in VS Code.

Step 3: Create a Virtual Environment

Run the following command in the terminal:

python -m venv .venv

Step 4: Activate the Virtual Environment

For Windows PowerShell:

.\.venv\Scripts\Activate.ps1

Step 5: Install Required Packages

pip install -r requirements.txt

6. Running the Project

Run the following command:

python app.py

Open the following address in your browser:

http://127.0.0.1:5000

The BlockGuard dashboard will open.

7. Testing

The project includes testing files:

test_blockchain.py – Tests blockchain security and data alteration.

test_fraud_detection.py – Tests fraud detection rules.

evaluate_performance.py – Evaluates fraud detection performance.

Run the tests using:

python test_blockchain.py
python test_fraud_detection.py
python evaluate_performance.py

8. Important Notes

The project uses simulated bank validators (Bank-A, Bank-B, and Bank-C).

Sample transactions are artificial and used for testing.

The blockchain is a Python-based prototype and not a live banking network.

Account salt is generated locally and is not included in the GitHub repository.

9. Project Purpose

The purpose of BlockGuard is to demonstrate how blockchain technology can support secure financial transactions, detect suspicious activities, and allow simulated banks to share fraud-related information.
