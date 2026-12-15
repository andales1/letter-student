import os

from flask import Flask, make_response, render_template, request

app = Flask(__name__, static_folder="public/static", static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 128 * 1024
MAX_NAME_LENGTH = 120
MAX_NOTE_LENGTH = 10_000

EXAMPLES = [
    {
        "recipient": "the shop volunteers",
        "sender": "Maya",
        "note": "Thanks for staying late to cut the acrylic. The rover panel fits.",
    },
    {
        "recipient": "Jordan",
        "sender": "Devon",
        "note": "Thanks for covering the Thursday screening booth.",
    },
]

@app.get("/health")
def health():
    return {"ok": True}


@app.get("/")
def home():
    return render_template("home.html", examples=EXAMPLES, result=None, error=None)


@app.post("/")
def compose():
    recipient = (request.form.get("recipient") or "").strip()
    sender = (request.form.get("sender") or "").strip()
    note = request.form.get("note") or ""
    if not recipient or not sender or not note.strip():
        return render_template(
            "home.html", examples=EXAMPLES, result=None,
            error="Recipient, sender, and a note are required.",
        ), 400
    if (
        len(recipient) > MAX_NAME_LENGTH or len(sender) > MAX_NAME_LENGTH
        or len(note) > MAX_NOTE_LENGTH
    ):
        return render_template(
            "home.html", examples=EXAMPLES, result=None,
            error=f"Names can be up to {MAX_NAME_LENGTH} characters and notes up to {MAX_NOTE_LENGTH:,}.",
        ), 400

    card = {"recipient": recipient, "sender": sender, "note": note}
    response = make_response(render_template(
        "home.html", examples=EXAMPLES, result=card, error=None,
    ))
    response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "3000")))
