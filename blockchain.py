from datetime import datetime, timezone

from security import (
    calculate_hash,
    create_merkle_root,
    generate_key_pair,
    sign_message,
    verify_signature
)


class Blockchain:

    def __init__(self):
        self.blocks = []

        self.validators = {
            "Bank-A": generate_key_pair(),
            "Bank-B": generate_key_pair(),
            "Bank-C": generate_key_pair()
        }

        self.validator_names = list(self.validators.keys())

        self.create_genesis_block()

    def create_genesis_block(self):

        block_data = {
            "index": 0,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "transactions": [],
            "previous_hash": "0",
            "merkle_root": create_merkle_root([]),
            "validator": "GENESIS"
        }

        block_data["hash"] = calculate_hash(block_data)
        block_data["signature"] = ""

        self.blocks.append(block_data)

    def add_block(self, transaction):

        previous_block = self.blocks[-1]

        validator_name = self.validator_names[
            (len(self.blocks) - 1) % len(self.validator_names)
        ]

        block_data = {
            "index": len(self.blocks),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "transactions": [transaction],
            "previous_hash": previous_block["hash"],
            "merkle_root": create_merkle_root([transaction]),
            "validator": validator_name
        }

        block_hash = calculate_hash(block_data)

        signature = sign_message(
            self.validators[validator_name],
            block_hash
        )

        block_data["hash"] = block_hash
        block_data["signature"] = signature

        self.blocks.append(block_data)

        return block_data

    def validate_chain(self, blocks=None):

        blocks = self.blocks if blocks is None else blocks

        if not isinstance(blocks, list) or not blocks:
            return False

        if len(blocks) != len(self.blocks):
            return False

        for index, block in enumerate(blocks):

            if not isinstance(block, dict):
                return False

            required_fields = {
                "index",
                "timestamp",
                "transactions",
                "previous_hash",
                "merkle_root",
                "validator",
                "hash",
                "signature"
            }

            if not required_fields.issubset(block.keys()):
                return False

            if block["index"] != index:
                return False

            if not isinstance(block["transactions"], list):
                return False

            block_data = {
                key: value
                for key, value in block.items()
                if key not in ("hash", "signature")
            }

            if calculate_hash(block_data) != block["hash"]:
                return False

            if block["merkle_root"] != create_merkle_root(
                block["transactions"]
            ):
                return False

            if index == 0:

                if block["previous_hash"] != "0":
                    return False

                if block["validator"] != "GENESIS":
                    return False

                if block["transactions"] != []:
                    return False

                if block["signature"] != "":
                    return False

                continue

            previous_block = blocks[index - 1]

            if block["previous_hash"] != previous_block["hash"]:
                return False

            expected_validator = self.validator_names[
                (index - 1) % len(self.validator_names)
            ]

            if block["validator"] != expected_validator:
                return False

            validator_name = block["validator"]

            if validator_name not in self.validators:
                return False

            valid_signature = verify_signature(
                self.validators[validator_name].public_key(),
                block["hash"],
                block["signature"]
            )

            if not valid_signature:
                return False

        return True