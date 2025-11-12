from flask import Flask, request, jsonify
import requests
import json

app = Flask(__name__)

# API endpoint for search by nickname
SEARCH_URL = "https://searchbynicknameapi.onrender.com/search?name={nickname}"

@app.route('/search', methods=['GET'])
def search_by_nickname():
    nickname = request.args.get('name')

    if not nickname:
        return jsonify({"error": "Missing name parameter"}), 400

    try:
        # Build the API URL
        api_url = SEARCH_URL.format(nickname=nickname)

        # Make request to the actual API
        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return jsonify(data)
        else:
            return jsonify({"error": f"API returned status {response.status_code}", "message": response.text}), response.status_code

    except requests.exceptions.RequestException as e:
        return jsonify({"error": "Request failed", "message": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "message": str(e)}), 500

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Search By Nickname API", "endpoint": "/search?name=<nickname>"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
