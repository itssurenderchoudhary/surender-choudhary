from flask import Flask, render_template, request, jsonify, redirect
import os
from search_engine import SearchEngine

app = Flask(__name__)

# Folder where text documents are stored
DOCUMENT_FOLDER = "documents"

# Create Search Engine
engine = SearchEngine()

# Search History
search_history = []


def load_documents():
    """
    Load all .txt files from documents folder
    """
    if not os.path.exists(DOCUMENT_FOLDER):
        os.makedirs(DOCUMENT_FOLDER)

    engine.clear()

    for filename in os.listdir(DOCUMENT_FOLDER):
        if filename.endswith(".txt"):

            path = os.path.join(DOCUMENT_FOLDER, filename)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            engine.add_document(filename, text)


load_documents()


@app.route("/")
def home():
    return render_template(
        "index.html",
        history=search_history[-5:]
    )


@app.route("/search", methods=["POST"])
def search():

    query = request.form.get("query", "").strip()

    if query == "":
        return redirect("/")

    results = engine.search(query)

    search_history.append(query)

    return render_template(
        "results.html",
        query=query,
        results=results,
        total=len(results)
    )


@app.route("/autocomplete")
def autocomplete():

    prefix = request.args.get("q", "")

    words = engine.autocomplete(prefix)

    return jsonify(words)


@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        file = request.files["document"]

        if file and file.filename.endswith(".txt"):

            filepath = os.path.join(
                DOCUMENT_FOLDER,
                file.filename
            )

            file.save(filepath)

            load_documents()

            return redirect("/")

    return render_template("admin.html")


@app.route("/history")
def history():

    return jsonify(search_history[::-1])


@app.route("/reload")
def reload_docs():

    load_documents()

    return "Documents Reloaded Successfully."


@app.route("/stats")
def stats():

    return jsonify({
        "documents": engine.total_documents(),
        "indexed_words": engine.total_words(),
        "searches": len(search_history)
    })


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )