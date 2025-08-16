from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import os

app = Flask(__name__)

# Example: simple echo bot
@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    # Get incoming message
    incoming_msg = request.values.get('Body', '').lower()
    resp = MessagingResponse()
    msg = resp.message()

    # Simple logic
    if 'hello' in incoming_msg:
        msg.body("Hello! I am your bot. How can I help you today?")
    elif 'bye' in incoming_msg:
        msg.body("Goodbye! Have a great day.")
    else:
        msg.body(f"You said: {incoming_msg}")

    return str(resp)

# Optional: health check route
@app.route("/")
def home():
    return "Bot is running!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
