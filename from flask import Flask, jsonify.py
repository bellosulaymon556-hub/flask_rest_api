from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return jsonify({'data': 'hello world'})

@app.route('/home/<int:num>', methods=['GET'])
def disp(num):
    return jsonify({'data': num ** 2})

@app.route('/home/<string:word>', methods=['GET'])
def john(word):
    return jsonify({'data':"hello"+" "+ word})

if __name__ == '__main__':
    app.run(debug=True)