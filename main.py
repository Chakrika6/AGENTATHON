import os
import sys

# Load environment variables (e.g. GEMINI_API_KEY / GROQ_API_KEY)
from dotenv import load_dotenv
load_dotenv()

from agents.orchestrator import run_retail_workflow

def main():
    print("Welcome to the Agentathon 2026 - Team Antigravity")
    
    # Path to the data. For the 3-hour mark, just change this to test_data.csv!
    target_data_file = "data/raw/test_data.csv"
    
    print(f"\nTarget File: {target_data_file}")
    print("\nStarting 'Hands-Off' Execution Phase...")
    
    run_retail_workflow(target_data_file)

if __name__ == "__main__":
    main()
