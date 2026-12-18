
import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/order", methods=["POST"])
def order():
    data = request.get_json(silent=True) or {}

    uc = data.get("uc", "")
    player_id = data.get("player_id", "")
    confirm_id = data.get("confirm_id", "")

    if uc not in ["60", "360", "720"]:
        return jsonify({"error": "Noto‘g‘ri UC tanlandi"}), 400

    if not player_id or not confirm_id:
        return jsonify({"error": "Player ID-ni to‘ldiring"}), 400

    if player_id != confirm_id:
        return jsonify({"error": "Player ID-lar mos kelmadi"}), 400

    message = (
        "🎮 PUBG UC DEMO BUYURTMASI\n\n"
        f"UC: {uc}\n"
        f"Player ID: {player_id}\n\n"
        "⚠️ Bu faqat demo buyurtma. Haqiqiy UC yuborilmaydi."
    )

    if not BOT_TOKEN or not ADMIN_CHAT_ID:
        return jsonify({"error": "Server sozlamalari kiritilmagan"}), 500

    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        response = requests.post(
            url,
            json={
                "chat_id": ADMIN_CHAT_ID,
                "text": message
            },
            timeout=15
        )
        response.raise_for_status()

        return jsonify({"success": True})

    except requests.RequestException:
        return jsonify({"error": "Telegramga yuborishda xatolik"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
