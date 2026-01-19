"""Get function in Flask"""
from flask import Flask, jsonify, request
from db_users import get_users

app = Flask(__name__)

@app.route('/users', methods=['GET'])
def search_users():
    name = request.args.get('name')
    data = get_users()
    if name:
        result = [d for d in data if d['name'] == name]
        # for item in data:
        #     if item['name'] == name:
        #         result.append(item)
    else:
        result = data
    return jsonify(result)

@app.route('/')
def index():
    return jsonify([])

if __name__ == '__main__':
    app.run()