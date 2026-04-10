import os
from dotenv import load_dotenv
from groq import Groq

def test_api():
    # Load .env variables
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key or api_key == "your_groq_api_key_here":
        print("❌ Error: You need to paste your authentic GROQ_API_KEY inside the .env file first!")
        return

    print("Submitting a basic ping to the Groq API (using llama-3.1-8b-instant)...")
    
    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": "If you receive this, reply with exactly 'Groq API connection is fully functional!'"}]
        )
        print("\nSUCCESS! Recieved response:")
        print(f">>> {response.choices[0].message.content}")
        
    except Exception as e:
        print("\nFAILED! Could not connect to Groq.")
        print(f"Error details: {e}")

if __name__ == "__main__":
    test_api()
