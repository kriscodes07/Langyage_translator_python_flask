from flask import Flask, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/translate', methods=['POST'])
def translate_text():
    data = request.get_json()
    text = data.get("text", "")
    lang = data.get("lang", "en")

    try:
        translated = GoogleTranslator(source='auto', target=lang).translate(text)
        return jsonify({"translated_text": translated})
    except Exception as e:
        return jsonify({"translated_text": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
