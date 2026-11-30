
import hashlib
import hmac
import json
import os
import base64

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey
)
from cryptography.exceptions import InvalidSignature


DATA_FOLDER = "data"
SALT_FILE = os.path.join(DATA_FOLDER, ".account_salt")


def get_salt():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(SALT_FILE):
        with open(SALT_FILE, "wb") as file:
            file.write(os.urandom(32))

    with open(SALT_FILE, "rb") as file:
        return file.read()


def hash_account(account_number):
    salt = get_salt()

    return hmac.new(
        salt,
        str(account_number).encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


def calculate_hash(data):
    encoded = json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":")
    ).encode("utf-8")

    return hashlib.sha256(encoded).hexdigest()


def create_merkle_root(items):
    if not items:
        return hashlib.sha256(b"").hexdigest()

    hashes = [calculate_hash(item) for item in items]

    while len(hashes) > 1:
        if len(hashes) % 2 != 0:
            hashes.append(hashes[-1])

        new_level = []

        for i in range(0, len(hashes), 2):
            combined = hashes[i] + hashes[i + 1]

            new_level.append(
                hashlib.sha256(combined.encode()).hexdigest()
            )

        hashes = new_level

    return hashes[0]


def generate_key_pair():
    return Ed25519PrivateKey.generate()


def sign_message(private_key, message):
    signature = private_key.sign(message.encode("utf-8"))

    return base64.b64encode(signature).decode("utf-8")


def verify_signature(public_key, message, signature):
    try:
        decoded_signature = base64.b64decode(signature)

        public_key.verify(
            decoded_signature,
            message.encode("utf-8")
        )

        return True

    except (InvalidSignature, ValueError):
        return False
