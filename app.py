from flask import Flask, request, jsonify, render_template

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

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)