from flask import Flask, request, jsonify, render_template

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash')

app = Flask(__name__)

@app.route('/count_tokens', methods=['POST'])
def count_tokens():
    data = request.get_json()
    paragraph = data.get('paragraph', '')
    
    # Token count: split the paragraph by spaces and count the words
    tokens = paragraph.split()
    token_count = len(tokens)
    
    return jsonify({'token_count': token_count})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_text', methods=['POST'])
def generate_text():
    data = request.get_json()
    prompt = data.get('prompt', '')

    if not prompt:
        return jsonify({'error': 'Prompt is required'}), 400

    try:
        response = model.generate_content(prompt)
        return jsonify({'generated_text': response.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)