import requests
import json

url = "http://localhost:11434/api/chat"
model_name = "timHan/llama3korean8B4QKM:latest"

headers = {
    "Content-Type": "application/json",
}

data = {
    "model": model_name,
    "messages": [
        {
            "role": "user",
            "content": "Hello, how are you?"
        }
    ],
    "stream": False
}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    response.raise_for_status() # Raise an exception for HTTP errors

    print("--- Raw Response Text ---")
    print(response.text)
    print("-------------------------")

    try:
        json_response = response.json()
        print("--- Parsed JSON Response ---")
        print(json.dumps(json_response, indent=2, ensure_ascii=False))
        print("----------------------------")
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error: {e}")
        print(f"Problematic text: {response.text[e.pos:e.pos+20]}...")

except requests.exceptions.RequestException as e:
    print(f"Request Error: {e}")
