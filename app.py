from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key="AIzaSyB-ZBGkPxJ7b7jnaagBuwgvrrvu3HvrVlA")
model = genai.GenerativeModel("gemini-2.5-flash")

# Music domain keywords
music_keywords = [
    "song", "track", "artist", "band", "album",
    "playlist", "lyrics", "genre", "music",
    "charts", "trending", "top song", "new release"
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "").lower()

    # Domain restriction: only music questions allowed
    if not any(word in user_message for word in music_keywords):
        return jsonify({
            "reply": "i wont answer to unrelated questions"
        })

    prompt = f"""
You are a helpful Music Chatbot.

Answer only questions related to music domain:
- Songs: title, release date, popularity
- Artists/Bands: biography, albums, collaborations
- Albums: tracklist, release year, genre
- Playlists: curated, trending, recommended
- Genres: description, top songs
- Lyrics: full or partial lines, song meaning
- Music trends: charts, new releases

Question: {user_message}
"""

    response = model.generate_content(prompt)

    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True)