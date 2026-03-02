import os
from flask import Flask, render_template, request, jsonify
from serpapi import GoogleSearch

app = Flask(__name__)

# Teri SerpApi Key (Wahi purani)
SERP_API_KEY = "49314940dc848d9d74c0a66da219c7a92a9bd033fa6e3bb9271a4da8e1d1b06a"

@app.route('/')
def home():
    # Yeh line tumhara wahi pehla wala HTML load karegi
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_leads():
    data = request.get_json()
    keyword = data.get('keyword')
    
    params = {
        "engine": "google_maps",
        "q": keyword,
        "api_key": SERP_API_KEY
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()
        local_results = results.get("local_results", [])
        
        leads = []
        for place in local_results:
            leads.append({
                "name": place.get("title", "N/A"),
                "phone": place.get("phone", "N/A"),
                "rating": place.get("rating", "N/A")
            })
        return jsonify(leads)
    except Exception as e:
        print(f"Error: {e}")
        return jsonify([]), 500

if __name__ == "__main__":
    app.run(debug=True)