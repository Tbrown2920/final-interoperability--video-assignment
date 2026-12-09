from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# ------------------------------------------------------------------
# GET endpoint that fetches car part data from the public NHTSA API
@app.route('/items', methods=['GET'])
def get_items():
    """
    Calls the public NHTSA Vehicle API, filters for variables 
    belonging to the 'Active Safety System' group, and returns 
    the array to the client.
    """
    # Updated URI to access public data about car parts
    url = "https://dot.gov"
    
    try:
        resp = requests.get(url, timeout=5)  # 5-second timeout
        resp.raise_for_status()              # Raise exception for HTTP errors
        
        # Parse the JSON response
        payload = resp.json()
        
        # The API payload wraps its list inside a "Results" key
        data = payload.get("Results", [])
        
        # Modified filter: Only include items whose GroupName equals "Active Safety System"
        filtered = [
            item for item in data 
            if item.get("GroupName") == "Active Safety System"
        ]
        
        return jsonify(filtered), 200
        
    except requests.exceptions.HTTPError as http_err:
        return jsonify({"error": f"HTTP error: {http_err}"}), resp.status_code
    except requests.exceptions.RequestException as err:
        return jsonify({"error": f"Network error: {err}"}), 503

# ------------------------------------------------------------------
# POST endpoint placeholder (Keep as a reference per assignment guidelines)
@app.route('/items', methods=['POST'])
def create_item():
    """
    Accepts JSON from the client, forwards it to an external API, and returns the response.
    """
    payload = request.get_json() or {}
    url = "https://dot.gov"
    
    try:
        resp = requests.post(url, json=payload, timeout=5)
        resp.raise_for_status()
        return jsonify(resp.json()), 201
    except requests.exceptions.HTTPError as http_err:
        return jsonify({"error": f"HTTP error: {http_err}"}), resp.status_code
    except requests.exceptions.RequestException as err:
        return jsonify({"error": f"Network error: {err}"}), 503

# ------------------------------------------------------------------
if __name__ == "__main__":
    # Run the Flask development server on http://localhost:5000
    app.run(debug=True, port=5000)
