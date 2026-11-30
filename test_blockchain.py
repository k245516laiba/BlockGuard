
from copy import deepcopy

from blockchain import Blockchain


def run_tampering_tests():

    tests = [
        ("Transaction Amount", lambda b: b[1]["transactions"][0].update({"amount": 999999})),
        ("Sender Account", lambda b: b[1]["transactions"][0].update({"sender": "FAKE"})),
        ("Receiver Account", lambda b: b[1]["transactions"][0].update({"receiver": "FAKE"})),
        ("Merkle Root", lambda b: b[1].update({"merkle_root": "FAKE_MERKLE_ROOT"})),
        ("Previous Block Hash", lambda b: b[1].update({"previous_hash": "FAKE_PREVIOUS_HASH"}))
    ]

    passed = 0

    print("\nBLOCKGUARD TAMPERING TESTS")
    print("-" * 40)

    for name, tamper_function in tests:

        chain = Blockchain()

        chain.add_block({
            "sender": "ACCOUNT_A",
            "receiver": "ACCOUNT_B",
            "amount": 5000
        })

        chain.add_block({
            "sender": "ACCOUNT_C",
            "receiver": "ACCOUNT_D",
            "amount": 8000
        })

        altered_blocks = deepcopy(chain.blocks)

        tamper_function(altered_blocks)

        result = chain.validate_chain(altered_blocks)

        if result is False:
            print(name + ": PASS - Tampering detected")
            passed += 1
        else:
            print(name + ": FAIL - Tampering not detected")

    print("-" * 40)
    print("Tests passed:", passed, "/ 5")


if __name__ == "__main__":
    run_tampering_tests()
