import functions_framework
import requests
from flask import jsonify
import json

@functions_framework.http
def yext_proxy(request):
    """HTTP Cloud Function to proxy Yext API requests"""

    # Enable CORS
    if request.method == 'OPTIONS':
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, POST',
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Max-Age': '3600'
        }
        return ('', 204, headers)

    # Set CORS headers for main request
    headers = {
        'Access-Control-Allow-Origin': '*'
    }

    try:
        # Get parameters from request
        entity_id = request.args.get('entityId')
        max_date = request.args.get('maxDate')

        if not entity_id or not max_date:
            return (jsonify({'error': 'Missing required parameters'}), 400, headers)

        # Yext API configuration
        YEXT_API_KEY = "a4b10ee786fe9d7a47d8432c947220d8"
        YEXT_BASE_URL = "https://api.yextapis.com/v2"
        YEXT_API_VERSION = "20240101"

        # Build Yext API URL
        url = f"{YEXT_BASE_URL}/accounts/me/reviews"
        params = {
            'api_key': YEXT_API_KEY,
            'v': YEXT_API_VERSION,
            'entityIds': entity_id,
            'publisherIds': 'GOOGLEMYBUSINESS',
            'status': 'LIVE',
            'maxPublisherDate': max_date,
            'limit': '1'
        }

        # Make request to Yext API
        response = requests.get(url, params=params)
        response.raise_for_status()

        # Return Yext response
        return (jsonify(response.json()), 200, headers)

    except requests.exceptions.RequestException as e:
        return (jsonify({'error': str(e)}), 500, headers)
    except Exception as e:
        return (jsonify({'error': str(e)}), 500, headers)
