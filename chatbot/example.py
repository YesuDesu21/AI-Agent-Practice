import requests
import json

# Configuration
OLLAMA_URL = "http://localhost:11434"
MODEL_NAME = "gemma4"  # Change this to whatever model you have downloaded

def test_ollama_connection():
    print("Checking Ollama connection...")
    try:
        # Ping the root endpoint
        response = requests.get(OLLAMA_URL)
        if response.status_code == 200:
            print("✓ Success: Ollama is running and accessible!\n")
            return True
        else:
            print(f"✗ Failed: Server responded with status code {response.status_code}\n")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to Ollama. Is the app running?\n")
        print("Make sure you've started Ollama or run 'ollama serve' in your terminal.\n")
        return False

def test_model_generation():
    print(f"Testing text generation with model '{MODEL_NAME}'...")
    generate_url = f"{OLLAMA_URL}/api/generate"
    
    payload = {
        "model": MODEL_NAME,
        "prompt": "Respond with just the word 'Hello' if you can read this.",
        "stream": False  # Disabling streaming makes it easier to parse a single response
    }
    
    try:
        response = requests.post(generate_url, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            model_response = result.get("response", "").strip()
            print("✓ Success: Model responded perfectly!")
            print(f"-> Model Output: \"{model_response}\"")
        else:
            print(f"✗ Error: Server returned status {response.status_code}")
            print(f"Details: {response.text}")
            
    except Exception as e:
        print(f"✗ Error during generation test: {e}")

if __name__ == "__main__":
    # 1. Verify the server is awake
    if test_ollama_connection():
        # 2. Verify the model can think/respond
        test_model_generation()