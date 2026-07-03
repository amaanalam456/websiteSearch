from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

MOCK_REPLIES = {
    "hero": [
        "NovaDash is an AI-powered analytics platform trusted by 10,000+ companies. Try it free for 14 days!",
        "NovaDash helps your team turn raw data into real-time decisions!"
    ],
    "features": [
        "NovaDash has 6 core features: Real-Time Analytics, AI Insights, Team Collaboration, 200+ Integrations, Custom Reports, and Security.",
        "The AI Insights feature automatically detects anomalies and forecasts trends!"
    ],
    "pricing": [
        "3 plans: Starter ($0/mo), Pro ($49/mo), and Enterprise (custom). All paid plans include a 14-day free trial.",
        "Annual billing saves you 20%!"
    ],
    "faq": [
        "You can cancel anytime, no cancellation fees.",
        "Your data is fully secure: SOC 2 Type II certified and GDPR compliant."
    ],
    "general": [
        "Hi! I'm the NovaDash assistant. Ask me anything about our product!",
        "I'm here to help! Ask about features, pricing, or anything else."
    ]
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "").strip()
    section = data.get("section", "general")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    reply = random.choice(MOCK_REPLIES.get(section, MOCK_REPLIES["general"]))
    return jsonify({"reply": reply, "section": section})

if __name__ == "__main__":
    app.run(debug=True, port=5000)