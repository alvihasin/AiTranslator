from flask import Flask, render_template, request
from translator import Translator

app = Flask(__name__, template_folder="templates", static_folder="static")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    src = "en"
    tgt = "fr"
    text = ""
    if request.method == "POST":
        text = request.form.get("text", "")
        src = request.form.get("src", "en")
        tgt = request.form.get("tgt", "fr")
        try:
            translator = Translator(src=src, tgt=tgt)
            result = translator.translate(text)
        except Exception as e:
            result = f"Error loading or translating model: {e}"
    return render_template("index.html", text=text, result=result, src=src, tgt=tgt)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
