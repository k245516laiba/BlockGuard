
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, function (char) {
        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        }[char];
    });
}

async function fetchData(url) {
    const response = await fetch(url);

    if (!response.ok) {
        throw new Error("Could not load " + url);
    }

    return response.json();
}

async function refreshDashboard() {
    try {
        const summary = await fetchData("/api/summary");

        document.getElementById("totalTransactions").textContent =
            summary.total_transactions;

        document.getElementById("normalTransactions").textContent =
            summary.normal_transactions;

        document.getElementById("fraudTransactions").textContent =
            summary.fraud_transactions;

        document.getElementById("totalBlocks").textContent =
            summary.total_blocks;

        const integrity = document.getElementById("integrityStatus");

        integrity.textContent = summary.integrity
            ? "Blockchain Secure"
            : "Blockchain Tampered";

        const transactions = await fetchData("/api/transactions");
        const alerts = await fetchData("/api/alerts");
        const registry = await fetchData("/api/registry");
        const blocks = await fetchData("/api/blocks");

        displayTransactions(transactions);
        displayAlerts(alerts);
        displayRegistry(registry);
        displayBlocks(blocks);

    } catch (error) {
        console.error(error);

        document.getElementById("integrityStatus").textContent =
            "Connection Error";
    }
}

function displayTransactions(transactions) {
    const table = document.getElementById("transactionTable");

    if (transactions.length === 0) {
        table.innerHTML =
            "<tr><td colspan='6'>No transactions found</td></tr>";
        return;
    }

    table.innerHTML = transactions.map(tx => `
        <tr>
            <td>${escapeHTML(tx.id)}</td>
            <td>${escapeHTML(tx.bank || "Bank-A")}</td>
            <td>${escapeHTML(tx.sender_hash.substring(0, 12))}...</td>
            <td>${escapeHTML(tx.receiver_hash.substring(0, 12))}...</td>
            <td>${Number(tx.amount).toLocaleString()}</td>
            <td class="${tx.status === "FRAUD" ? "fraud" : "normal"}">
                ${escapeHTML(tx.status)}
            </td>
        </tr>
    `).join("");
}

function displayAlerts(alerts) {
    const container = document.getElementById("alerts");

    if (alerts.length === 0) {
        container.innerHTML = "No fraud alerts.";
        return;
    }

    container.innerHTML = alerts.map(alert => `
        <div class="alert-item">
            <strong>Fraud Alert</strong>
            <p>Transaction: ${escapeHTML(alert.transaction_id)}</p>
            <p>Account Hash: ${escapeHTML(alert.account_hash.substring(0, 16))}...</p>
            <p>Amount: PKR ${Number(alert.amount).toLocaleString()}</p>
            <p>Reason: ${escapeHTML(alert.reasons.join(", "))}</p>
            <p>Reported By: ${escapeHTML(alert.bank || "Bank-A")}</p>
        </div>
    `).join("");
}

function displayRegistry(registry) {
    const container = document.getElementById("registry");

    if (registry.length === 0) {
        container.innerHTML = "No suspicious accounts.";
        return;
    }

    container.innerHTML = registry.map(account => `
        <div class="registry-item">
            <strong>Suspicious Account</strong>
            <p>Account Hash: ${escapeHTML(account.account_hash)}</p>
            <p>Last Flagged: ${escapeHTML(account.last_flagged)}</p>
            <p>Reason: ${escapeHTML(account.reasons.join(", "))}</p>
            <p>Reported By: ${escapeHTML(account.bank || "Bank-A")}</p>
        </div>
    `).join("");
}

function displayBlocks(blocks) {
    const container = document.getElementById("blocks");

    container.innerHTML = blocks.map(block => `
        <div class="block-item">
            <strong>Block #${block.index}</strong>
            <p>Validator: ${escapeHTML(block.validator)}</p>
            <p>Transactions: ${block.transactions.length}</p>
            <p>Hash: ${escapeHTML(block.hash)}</p>
            <p>Previous Hash: ${escapeHTML(block.previous_hash)}</p>
        </div>
    `).join("");
}


// Submit a new transaction

document.getElementById("transactionForm").addEventListener(
    "submit",
    async function (event) {
        event.preventDefault();

        const sender = document.getElementById("sender").value;
        const receiver = document.getElementById("receiver").value;
        const amount = document.getElementById("amount").value;
        const bank = document.getElementById("bank").value;

        const message = document.getElementById("formMessage");

        try {
            const response = await fetch("/api/submit", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    sender: sender,
                    receiver: receiver,
                    amount: amount,
                    bank: bank
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error);
            }

            message.textContent = result.message;
            message.style.color = "green";

            document.getElementById("transactionForm").reset();

            await refreshDashboard();

        } catch (error) {
            message.textContent = error.message;
            message.style.color = "red";
        }
    }
);


// Load sample transactions

document.getElementById("loadSamples").addEventListener(
    "click",
    async function () {
        try {
            const response = await fetch("/api/load-samples", {
                method: "POST"
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Could not load samples");
            }

            document.getElementById("testMessage").textContent =
                result.message;

            await refreshDashboard();

        } catch (error) {
            document.getElementById("testMessage").textContent =
                error.message;
        }
    }
);


// Test blockchain integrity

document.getElementById("tamperTest").addEventListener(
    "click",
    async function () {
        try {
            const response = await fetch("/api/tamper-test", {
                method: "POST"
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error || "Tamper test failed");
            }

            const message = document.getElementById("testMessage");

            if (
                result.tampered_chain_valid === false &&
                result.actual_chain_valid === true
            ) {
                message.textContent =
                    "Tampering detected! Original blockchain is still secure.";

                message.style.color = "green";

            } else {
                message.textContent =
                    "Blockchain integrity test needs investigation.";

                message.style.color = "red";
            }

            await refreshDashboard();

        } catch (error) {
            document.getElementById("testMessage").textContent =
                error.message;
        }
    }
);


// Check account in shared fraud registry

document.getElementById("registryCheckForm").addEventListener(
    "submit",
    async function (event) {
        event.preventDefault();

        const account =
            document.getElementById("checkAccount").value.trim();

        const bank =
            document.getElementById("checkBank").value;

        const message =
            document.getElementById("registryCheckMessage");

        message.textContent = "Checking account...";
        message.style.color = "black";

        try {
            const response = await fetch("/api/registry/check", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    account: account,
                    bank: bank
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.error);
            }

            if (result.found) {
                message.textContent =
                    "FRAUD DETECTED! " +
                    result.message +
                    ". Checked by: " + result.checked_by +
                    ". Reason: " + result.record.reasons.join(", ");

                message.style.color = "red";

            } else {
                message.textContent =
                    "ACCOUNT NOT FOUND. Checked by: " +
                    result.checked_by;

                message.style.color = "green";
            }

        } catch (error) {
            message.textContent = error.message;
            message.style.color = "red";
        }
    }
);


// Load dashboard when website opens

refreshDashboard();
