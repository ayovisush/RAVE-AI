from flask import Flask, request, jsonify, render_template
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

GEMINI_API_KEY = "AIzaSyBQyTTCJeUqmshBXVoxX0VEbPYGE6RMr-o"
GEMINI_MODEL = "gemini-2.5-flash"  # ✅ YOUR BEST MODEL - FAST & POWERFUL!
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1/models/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"

@app.route('/')
def home():
    return render_template('Main.html')

@app.route('/search', methods=['POST'])
def search():
    try:
        data = request.get_json()
        query = data.get("query", "")
        if not query:
            return jsonify({"error": "Query required"}), 400

        payload = {
            "contents": [{"parts": [{"text": query}]}],
            "generationConfig": {"temperature": 0.7, "maxOutputTokens": 1024}
        }

        print(f"🔍 Query: {query}")
        response = requests.post(GEMINI_URL, json=payload)
        data = response.json()

        print(f"✅ Status: {response.status_code}")
        
        if "error" in data:
            return jsonify({"error": data["error"]["message"]}), 400

        ai_response = data["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"result": ai_response})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)