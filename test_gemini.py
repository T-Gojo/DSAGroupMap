#!/usr/bin/env python3
import sys
print("TEST 1", file=sys.stdout, flush=True)
print("TEST 2", file=sys.stderr, flush=True)

import asyncio
import os
from dotenv import load_dotenv

print("TEST 3", flush=True)

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

print(f"API key loaded: {bool(api_key)}", flush=True)

from google import genai
from google.genai.types import GenerateContentConfig, ToolListUnion

print("Imports successful", flush=True)

client = genai.Client(api_key=api_key)
print("Client created", flush=True)

async def test():
    print("In async function", flush=True)
    tools = [{"url_context": {}}]
    
    print("Making API call...", flush=True)
    response = await client.aio.models.generate_content(
        model="gemini-2.5-flash",
        contents="What is 2+2?",
        config=GenerateContentConfig(tools=tools),
    )
    
    print("Response received:", flush=True)
    print(response.text, flush=True)

if __name__ == "__main__":
    print("Running main", flush=True)
    asyncio.run(test())
    print("Done", flush=True)
