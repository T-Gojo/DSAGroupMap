import asyncio
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai.types import GenerateContentConfig, ToolListUnion
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()

# Check for API key
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("❌ Error: GOOGLE_API_KEY not found in environment variables")
    print("\nPlease create a .env file with your Google API key:")
    print("  GOOGLE_API_KEY=your_api_key_here")
    print("\nGet your API key from: https://aistudio.google.com/apikey")
    sys.exit(1)

client = genai.Client(api_key=api_key)
model_id = "gemini-2.5-flash"
console = Console()


def render_response(response, title: str, filename: str):
    """Write the response to a markdown file."""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n\n")
        
        for each in response.candidates[0].content.parts:
            f.write(each.text)
            f.write("\n\n")
        
        f.write(f"\n---\n\n**URL Context Metadata:**\n\n")
        f.write(f"```\n{response.candidates[0].url_context_metadata}\n```\n")
    
    print(f"✅ Output written to: {filename}")


async def compare_pricing():
    tools: ToolListUnion = [
        {"url_context": {}},
    ]

    url1 = "https://openai.com/api/pricing/"
    url2 = "https://www.anthropic.com/pricing"
    response = await client.aio.models.generate_content(
        model=model_id,
        contents=f"Compare the API pricing between OpenAI {url1} and Anthropic {url2}, group models by category (small vs small, medium vs medium, etc.) and provide a summary of the differences.",
        config=GenerateContentConfig(
            tools=tools,
        ),
    )

    render_response(response, "API Pricing Comparison Report", "api_pricing_comparison.md")


async def analyze_pdfs():
    tools: ToolListUnion = [
        {"url_context": {}},
    ]

    url1 = "https://arxiv.org/pdf/2412.19437"
    url2 = "https://arxiv.org/pdf/2505.09388"

    response = await client.aio.models.generate_content(
        model=model_id,
        contents=f"Compare the technical report of DeepSeek V3 {url1} and Qwene {url2}, and build a report highlighting the key differences.",
        config=GenerateContentConfig(
            tools=tools,
        ),
    )

    render_response(response, "Technical Report Comparison", "technical_report_comparison.md")


if __name__ == "__main__":
    import sys
    print("Starting script...", flush=True)
    sys.stdout.flush()
    try:
        asyncio.run(analyze_pdfs())
        print("Script completed successfully", flush=True)
    except Exception as e:
        print(f"Error occurred: {type(e).__name__}: {e}", flush=True)
        import traceback
        traceback.print_exc()



















