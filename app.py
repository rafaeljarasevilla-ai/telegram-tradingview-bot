from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# As variáveis serão configuradas no Railway
TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

@app.route("/", methods=["GET"])
def home():
    return "Webhook ativo! 🚀", 200

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json() or {}
    mensagem = data.get("message", "📡 Alerta recebido do TradingView (sem texto definido)")
    
    texto = f"📈 {mensagem}"
    resp = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": texto}
    )

    return jsonify({"status": "ok", "telegram_status": resp.status_code}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
