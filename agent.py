import sys
from typing import Literal
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from ingest import extract_pages, chunk_pages
from retrieve import build_index, search

load_dotenv()
client = genai.Client()

class Verdict(BaseModel):
    verdict: Literal["SUPPORTED", "REFUTED", "NOT ENOUGH EVIDENCE"]
    pages: list[int]
    reason: str

def judge(claim, results):
    evidence = "\n\n".join(f"[Page {r['page']}] {r['text']}" for r in results)
    prompt = f"""Judge the claim using ONLY the evidence below.
If the evidence does not settle it, answer NOT ENOUGH EVIDENCE.
Cite the page numbers you used.

Claim: {claim}

Evidence:
{evidence}"""
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt,
        config={"response_mime_type": "application/json", "response_schema": Verdict},
    )
    return response.parsed

if __name__ == "__main__":
    chunks = chunk_pages(extract_pages(sys.argv[1]))
    results = search(sys.argv[2], chunks, build_index(chunks))
    print(judge(sys.argv[2], results))

print("agent created")