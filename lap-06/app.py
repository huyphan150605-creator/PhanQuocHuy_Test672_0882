from flask import Flask, render_template, request, jsonify
from railfence import RailFenceCipher
 
app = Flask(__name__)
cipher = RailFenceCipher()
 
@app.route('/')
def index():
    return render_template('index.html')
 
@app.route('/encrypt', methods=['POST'])
def encrypt():
    data = request.get_json()
    plain_text = data.get('text', '')
    num_rails = int(data.get('rails', 3))
    if not plain_text:
        return jsonify({'error': 'Vui lòng nhập văn bản'}), 400
    if num_rails < 2:
        return jsonify({'error': 'Số rails phải >= 2'}), 400
    result = cipher.rail_fence_encrypt(plain_text, num_rails)
    return jsonify({'result': result})
 
@app.route('/decrypt', methods=['POST'])
def decrypt():
    data = request.get_json()
    cipher_text = data.get('text', '')
    num_rails = int(data.get('rails', 3))
    if not cipher_text:
        return jsonify({'error': 'Vui lòng nhập văn bản'}), 400
    if num_rails < 2:
        return jsonify({'error': 'Số rails phải >= 2'}), 400
    result = cipher.rail_fence_decrypt(cipher_text, num_rails)
    return jsonify({'result': result})
 
if __name__ == '__main__':
    app.run(debug=True)