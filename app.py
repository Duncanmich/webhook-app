from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Change this to your secret key
SECRET = "mysecret123"

@app.route('/webhook', methods=['POST'])
def webhook():
    # Security check
    api_key = request.args.get("api_key")
    if api_key != SECRET:
        return jsonify({"error": "Unauthorized"}), 403

    data = request.json
    print("Received:", data)

    # Forward to your InfinityFree site
    try:
        requests.post("https://tunetips.site/save.php", json=data)
    except Exception as e:
        print("Forward error:", e)

    return jsonify({"status": "ok"}), 200


@app.route('/')
def home():
    return "Webhook running"