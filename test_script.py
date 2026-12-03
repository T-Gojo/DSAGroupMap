#!/usr/bin/env python3
print("Script started")
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
print(f"API key found: {bool(api_key)}")

if not api_key:
    print("No API key - exiting")
else:
    print("API key present")
