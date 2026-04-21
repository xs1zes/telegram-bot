from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Bot is running"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    return jsonify({"ok": True, "received": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    
