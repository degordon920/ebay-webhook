import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

VERIFICATION_TOKEN = "MaranathaMgmt2026SecureVerifyToken0001"
ENDPOINT_URL = "https://ebay-webhook-w4o9.onrender.com/ebay-deletion"

@app.route("/ebay-deletion", methods=["GET", "POST"])
def ebay_deletion():
    if request.method == "GET":
        challenge_code = request.args.get("challenge_code", "")
        hash_input = challenge_code + VERIFICATION_TOKEN + ENDPOINT_URL
        hash_value = hashlib.sha256(hash_input.encode("utf-8")).hexdigest()
        response = jsonify({"challengeResponse": hash_value})
        response.headers["Content-Type"] = "application/json"
        return response, 200
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run()
