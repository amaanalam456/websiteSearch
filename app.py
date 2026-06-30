from flask import Flask, render_template, request, jsonify
import anthropic
import os

app = Flask(__name__)

# Section-specific system prompts
SECTION_CONTEXTS = {
    "hero": """You are a helpful assistant for the Hero/Overview section of this SaaS product website.
This section introduces NovaDash — an AI-powered analytics platform.
Key points: 
- NovaDash helps teams visualize data in real-time
- Trusted by 10,000+ companies worldwide
- Free 14-day trial, no credit card required
- Main CTA: "Get Started Free"
Answer questions about what NovaDash is and its general value proposition.""",

    "features": """You are a helpful assistant for the Features section of this website.
This section covers NovaDash's core features:
1. Real-Time Analytics — Live dashboards updating every second with drag-and-drop widgets
2. AI Insights — Automated anomaly detection and trend forecasting powered by ML
3. Team Collaboration — Shared workspaces, comments, and role-based access control
4. Integrations — 200+ native integrations including Slack, Salesforce, Google Sheets, AWS
5. Custom Reports — Schedule and auto-export reports in PDF, CSV, or Excel
6. Security & Compliance — SOC 2 Type II certified, GDPR compliant, SSO support
Answer questions about specific features and capabilities.""",

    "pricing": """You are a helpful assistant for the Pricing section of this website.
NovaDash pricing plans:
- Starter: $0/month — Up to 3 users, 5 dashboards, 30-day data history, community support
- Pro: $49/month — Up to 25 users, unlimited dashboards, 1-year history, priority support, AI insights
- Enterprise: Custom pricing — Unlimited users, custom data retention, dedicated support, SSO, SLA
All paid plans include a 14-day free trial. Annual billing saves 20%.
Answer questions about pricing, what's included, and plan comparisons.""",

    "faq": """You are a helpful assistant for the FAQ section of this website.
Common questions and answers:
- Can I cancel anytime? Yes, cancel anytime with no cancellation fees.
- Is there a free trial? Yes, 14 days free on all paid plans, no credit card needed.
- What data sources are supported? 200+ integrations including databases, APIs, CSV uploads.
- Is my data secure? Yes — SOC 2 Type II, GDPR compliant, AES-256 encryption at rest.
- Can I migrate from another tool? Yes, the team offers free white-glove migration support on Pro and Enterprise.
- How does billing work? Monthly or annual. Annual saves 20%. Invoices sent by email.
Answer questions based on these FAQs and general product knowledge.""",

    "general": """You are a helpful assistant for NovaDash, an AI-powered analytics SaaS platform.
Help visitors understand the product, features, pricing, and how to get started.
Be friendly, concise, and helpful. If you don't know something specific, suggest they contact support."""
}

client = anthropic.Anthropic()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "").strip()
    section = data.get("section", "general")
    history = data.get("history", [])

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    system_prompt = SECTION_CONTEXTS.get(section, SECTION_CONTEXTS["general"])

    # Build messages from history + new message
    messages = []
    for entry in history[-6:]:  # Keep last 6 turns for context
        messages.append({"role": entry["role"], "content": entry["content"]})
    messages.append({"role": "user", "content": user_message})

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=512,
            system=system_prompt,
            messages=messages
        )
        reply = response.content[0].text
        return jsonify({"reply": reply, "section": section})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
