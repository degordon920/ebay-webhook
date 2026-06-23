import hashlib
import json
from flask import Flask, request, jsonify

app = Flask(__name__)

VERIFICATION_TOKEN = "MaranathaMgmt2026SecureVerifyToken0001"

@app.route("/ebay-deletion", methods=["GET", "POST"])
def ebay_deletion():
    if request.method == "GET":
        challenge_code = request.args.get("challenge_code", "")
        hash_value = hashlib.sha256(
            (challenge_code + VERIFICATION_TOKEN + request.url).encode()
        ).hexdigest()
        return jsonify({"challengeResponse": hash_value})
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run()
