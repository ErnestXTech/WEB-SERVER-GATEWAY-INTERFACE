
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def homepage():
    return jsonify({
        'message': 'this is wsgi homepage',
        'server': 'WSGI Application'
    })

@app.route('/student')
def student():
    return jsonify([
        {
            'message': 'this is wsgi homepage',
            'server': 'WSGI Application'
        },
        {
            'id': 1,
            'name': 'wale the bad boy',
            'course': 'python'
        }
    ])


    app.run(debug=True)

