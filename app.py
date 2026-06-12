from flask import Flask, request
import requests
import os

app = Flask(__name__)

TOKEN = os.environ.get("BOT_TOKEN")

MESSAGE = """📣 BONJOUR À TOUS

🛡️ POUR NOTRE SÉCURITÉ AINSI QUE LA VÔTRE

POUR TOUTE PREMIÈRE COMMANDE, NOUS VOUS DEMANDONS DE BIEN VOULOIR NOUS ENVOYER :

📹 UNE COURTE VIDÉO SELFIE DANS LAQUELLE VOUS DEVEZ DIRE :

📝 « CULLINANSHOP33 » + LA DATE DU JOUR

✅ CETTE VÉRIFICATION NOUS PERMET DE CONFIRMER VOTRE IDENTITÉ ET DE GARANTIR DES ÉCHANGES SÉRIEUX ET SÉCURISÉS POUR TOUS.

🙏 MERCI DE VOTRE COMPRÉHENSION"""

users = set()

@app.route("/", methods=["GET"])
def home():
    return "Bot actif"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        user_id = data["message"]["from"]["id"]

        if user_id not in users:
            users.add(user_id)

            requests.post(
                f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                json={
                    "chat_id": chat_id,
                    "text": MESSAGE
                }
            )

    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
