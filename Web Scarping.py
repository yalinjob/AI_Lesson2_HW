import os
import re
import requests
from bs4 import BeautifulSoup

from google import genai


def fetch_html(url: str, timeout: int = 20) -> str:
    headers = {
        # Many sites block requests without a user-agent
        "User-Agent": "Mozilla/5.0 (compatible; TextSummarizer/1.0)"
    }
    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    return resp.text


def clean_web_text(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    # Remove non-content elements
    for tag in soup(["script", "style", "noscript", "svg", "canvas", "iframe"]):
        tag.decompose()

    # Prefer main/article if present (best-effort)
    main = soup.find("main") or soup.find("article") or soup.body or soup
    text = main.get_text(separator=" ")

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text


def chunk_text(text: str, max_chars: int = 12000) -> list[str]:
    """
    Gemini has input limits; chunking keeps requests safe.
    max_chars is a practical approximation (not exact token counting).
    """
    if len(text) <= max_chars:
        return [text]

    chunks = []
    start = 0
    while start < len(text):
        end = min(start + max_chars, len(text))
        chunks.append(text[start:end])
        start = end
    return chunks


def gemini_summarize(text: str, model: str = "gemini-2.5-flash") -> str:


    client = genai.Client(api_key="AIzaSyBOvxQjkwgIDaFcVPhs9AjjlZSQKI6M8Og")

    prompt = f"""
Summarize the following webpage content.
Requirements:
- 5-8 bullet points
- Include key facts, numbers, and names if present
- End with a 1-sentence takeaway

CONTENT:
{text}
""".strip()

    resp = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return resp.text or ""


def main():
    url = input("Enter URL to summarize: ").strip()
    if not url:
        print("No URL provided.")
        return

    print("\nFetching page...")
    html = fetch_html(url)

    print("Cleaning text...")
    cleaned = clean_web_text(html)

    if not cleaned:
        print("No readable text found on this page.")
        return

    # If long, summarize chunks then summarize the summaries
    chunks = chunk_text(cleaned, max_chars=12000)

    if len(chunks) == 1:
        print("\n--- Summary ---")
        print(gemini_summarize(chunks[0]))
        return

    print(f"Page is long. Summarizing {len(chunks)} chunks...")
    partial_summaries = []
    for i, ch in enumerate(chunks, start=1):
        print(f"Summarizing chunk {i}/{len(chunks)}...")
        partial_summaries.append(gemini_summarize(ch))

    combined = "\n\n".join(partial_summaries)

    print("\nCreating final summary from partial summaries...")
    final = gemini_summarize(
        "PARTIAL SUMMARIES:\n" + combined + "\n\nCreate a single consolidated summary."
    )

    print("\n--- Final Summary ---")
    print(final)


if __name__ == "__main__":
    main()
