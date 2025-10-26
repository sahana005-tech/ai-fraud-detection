from flask import Flask, request, jsonify
import time, random, string

app = Flask(__name__)

linked_accounts = {}
transactions_log = []

@app.route('/link_account', methods=['POST'])
def link_account():
    data = request.get_json()
    phone = data.get("phone", "Unknown")
    acc_id = "DUMMY-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    linked_accounts[acc_id] = {"phone": phone, "balance": 0}
    return jsonify({"message": "Dummy account linked successfully", "account_id": acc_id})

@app.route('/predict', methods=['POST'])
def predict_transaction():
    data = request.get_json()
    acc_id = data.get("account_id")
    if not acc_id or acc_id not in linked_accounts:
        acc_id = "DUMMY-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        linked_accounts[acc_id] = {"phone": "auto-generated"}

    amount = float(data.get("amount", 0))
    balance = float(data.get("account_balance", 1))
    age = float(data.get("age", 25))
    gender = data.get("gender", "Male")
    country = data.get("country", "India")

    risk_score = (amount / (balance + 1)) * 100
    if risk_score > 100:
        risk_score = 99.9

    if risk_score >= 90:
        action = "blocked"
        message = "🚨 Transaction Blocked Automatically"
    elif 50 <= risk_score < 90:
        action = "verify"
        message = "⚠️ Verification Required"
    else:
        action = "genuine"
        message = "✅ Genuine Transaction"

    tx_id = f"TX-{int(time.time())}-{random.randint(100,999)}"
    transaction = {
        "tx_id": tx_id,
        "account_id": acc_id,
        "amount": amount,
        "balance": balance,
        "age": age,
        "risk_score": round(risk_score, 2),
        "action": action,
        "message": message,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    transactions_log.append(transaction)
    return jsonify(transaction)

@app.route('/logs', methods=['GET'])
def get_logs():
    return jsonify(transactions_log)

@app.route('/')
def home():
    return jsonify({"status": "Backend live!", "routes": ["/link_account", "/predict", "/logs"]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
