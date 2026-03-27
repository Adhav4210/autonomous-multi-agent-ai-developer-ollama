import requests
import time
from config import OLLAMA_URL, OLLAMA_TIMEOUT, OLLAMA_RETRIES, TEMPERATURE, MAX_TOKENS, TOP_P

def call_ollama(prompt: str, model: str = "llama3") -> str:
    """
    Call local Ollama LLM and return the response text.

    Args:
        prompt (str): The prompt to send to the model
        model  (str): Ollama model name from config
    Returns:
        str: Model response text, or empty string on failure
    """

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": TEMPERATURE,
            "top_p": TOP_P,
            "num_predict": MAX_TOKENS,
        }
    }

    for attempt in range(1, OLLAMA_RETRIES + 1):
        try:
            print(f"   🤖 Calling {model} (attempt {attempt}/{OLLAMA_RETRIES})...")

            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=OLLAMA_TIMEOUT
            )

            if response.status_code != 200:
                print(f"   ⚠️  Ollama returned HTTP {response.status_code}: {response.text}")
                raise Exception(f"HTTP {response.status_code}")

            data = response.json()

            if "response" not in data:
                print(f"   ⚠️  Unexpected Ollama response format: {data}")
                raise Exception("Missing 'response' key in Ollama output")

            result = data["response"].strip()

            if not result:
                print(f"   ⚠️  {model} returned empty response on attempt {attempt}")
                raise Exception("Empty response from model")

            print(f"   ✅ {model} responded ({len(result.splitlines())} lines)")
            return result

        except requests.exceptions.ConnectionError:
            print(f"   ❌ Cannot connect to Ollama at {OLLAMA_URL}")
            print("   💡 Fix: Run 'ollama serve' in a separate terminal")
            return ""

        except requests.exceptions.Timeout:
            print(f"   ❌ Ollama timed out on attempt {attempt}/{OLLAMA_RETRIES}")
            if attempt < OLLAMA_RETRIES:
                wait = attempt * 5
                print(f"   ⏳ Waiting {wait}s before retry...")
                time.sleep(wait)

        except Exception as e:
            print(f"   ❌ Ollama error on attempt {attempt}/{OLLAMA_RETRIES}: {e}")
            if attempt < OLLAMA_RETRIES:
                time.sleep(3)

    print(f"   🚨 All {OLLAMA_RETRIES} attempts failed for model: {model}")
    return ""