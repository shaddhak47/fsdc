import requests
import json

API_URL = "http://127.0.0.1:8000/ping"

def send_ping():
    """
    Sends a ping request to the server.
    """
    # THE BUG IS HERE on the client side.
    # This payload sends the key 'data' as requested in the prompt,
    # but it will fail because the buggy server expects 'message'.
    payload = {"data": "ping"}
    
    headers = {"Content-Type": "application/json"}
    
    print(f"▶️  Sending request to {API_URL} with payload: {payload}")
    
    try:
        response = requests.post(API_URL, data=json.dumps(payload), headers=headers)
        
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status() 
        
        print(f"✅ Success!")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
    except Exception as err:
        print(f"❌ An other error occurred: {err}")


if __name__ == "__main__":
    send_ping()