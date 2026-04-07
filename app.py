from flask import Flask, request, jsonify
from ethics import ethics_filter
from scoring import trust_score
from audit import log_event

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    user_input = data.get("input", "")

    # Ethics layer
    filtered_input, flagged = ethics_filter(user_input)

    # Simulated LLM response (placeholder)
    response = f"LLM response to: {filtered_input}"

    # Score
    score = trust_score(filtered_input, response)

    # Audit log
    log_event(filtered_input, response, score, flagged)

    return jsonify({
        "input": filtered_input,
        "response": response,
        "score": score,
        "flagged": flagged
    })

if __name__ == "__main__":
    app.run(debug=True)
