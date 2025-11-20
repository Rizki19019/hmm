from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

message_today = (
    "Akhirnya kepencet juga tombolnya 😂<br>"
    "Tenang, cuma mau bilang sesuatu buat hari ini."
)

mood_responses = {
    "capek": "Berat banget ya hari ini. sini cerita dikit ke aku 😌 biar hati kamu agak lega",
    "lumayan": "Lumayan? Tapi aku yakin kamu pura-pura kuat. Ngaku aja😏",
    "hidup": "Masih hidup? Boleh juga kamu hari ini😌"
}

stickers = [
    "stickers/sticker1.gif",
    "stickers/sticker2.gif",
    "stickers/sticker3.gif"
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/message")
def message():
    return render_template("message.html", message_today=message_today)

@app.route("/choose", methods=["POST"])
def choose_mood():
    mood = request.form.get("mood")
    return redirect(url_for("result", mood=mood))

@app.route("/result/<mood>")
def result(mood):
    mood_text = mood_responses.get(mood, "Mood tidak dikenali.")
    sticker = random.choice(stickers)
    encouragement = (
        "Terima kasih sudah bertahan hari ini. "
        "Walaupun capek atau ribet, kamu tetap melangkah. "
        "Istirahat yang cukup malam ini, kamu butuh itu. 🌙"
    )
    return render_template(
        "result.html",
        mood_text=mood_text,
        sticker=sticker,
        encouragement=encouragement
    )

if __name__ == "__main__":
    app.run(debug=True)
