from flask import Flask, jsonify, render_template, request

from faq_data import FAQS
from nlp import FAQMatcher

app = Flask(__name__)
matcher = FAQMatcher(FAQS)


@app.get("/")
def index():
    return render_template("index.html", faqs=FAQS)


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = str(payload.get("question", "")).strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    match = matcher.match(question)
    if match is None:
        return jsonify(
            {
                "answer": "I couldn't find a close match. Try asking about your account, billing, plan, privacy, or support.",
                "matched": False,
            }
        )

    return jsonify({"answer": match["answer"], "matched": True, "faq": match})


if __name__ == "__main__":
    app.run(debug=True)
