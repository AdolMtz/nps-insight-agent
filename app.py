from flask import Flask, render_template, request, jsonify, session
from agent import ask_agent, load_data, compute_stats
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)


@app.route("/")
def index():
    df = load_data()
    stats = compute_stats(df)
    return render_template("index.html", stats=stats)


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Pregunta vacía"}), 400

    if "history" not in session:
        session["history"] = []

    answer = ask_agent(question, session["history"])

    session["history"].append({"role": "user", "content": question})
    session["history"].append({"role": "assistant", "content": answer})
    session["history"] = session["history"][-12:]
    session.modified = True

    return jsonify({"answer": answer})


@app.route("/stats")
def stats():
    df = load_data()
    s = compute_stats(df)
    return jsonify(s)


if __name__ == "__main__":
    app.run(debug=True, port=5000)