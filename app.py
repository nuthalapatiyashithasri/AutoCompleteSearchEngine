from flask import Flask, render_template, request, jsonify
from search_engine import SearchEngine

app = Flask(__name__)

engine = SearchEngine()
engine.load_words("data/words.txt")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/autocomplete")
def autocomplete():

    prefix = request.args.get("q", "")

    suggestions = engine.get_suggestions(prefix)

    return jsonify(suggestions)


@app.route("/search")
def search():

    word = request.args.get("word", "")

    engine.record_search(word)

    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)