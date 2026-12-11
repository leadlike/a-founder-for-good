"""
gemini_fallback.py — Get the most out of the Gemini API free tier.

How it works: each Gemini model has its own free limits (per minute and per
day). Models are tried in order of preference; when one answers "quota
reached" (HTTP 429), the script moves on to the next one.

Usage :
    export GEMINI_API_KEY="your_key"             # key created in Google AI Studio
    python3 gemini_fallback.py "Summarize this text: ..."

Before using it:
    - Check the current MODEL NAMES and their free limits in Google AI Studio
      (https://aistudio.google.com/rate-limit). Models change and get retired;
      update the MODELS list below.
    - Follow Google's terms of use. Creating more API keys does not
      multiply your limits.

No external dependencies: Python standard library only.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request

# Best first, lightest last. ADAPT to the models available in AI Studio.
MODELS = [
    os.environ.get("GEMINI_MODEL_1", "gemini-pro-latest"),
    os.environ.get("GEMINI_MODEL_2", "gemini-flash-latest"),
    os.environ.get("GEMINI_MODEL_3", "gemini-flash-lite-latest"),
]

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def ask(model: str, prompt: str, api_key: str) -> str:
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        API_URL.format(model=model),
        data=body,
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["candidates"][0]["content"]["parts"][0]["text"]


def ask_with_fallback(prompt: str) -> str:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("Set the GEMINI_API_KEY environment variable.")

    for model in MODELS:
        for attempt in range(2):  # one retry in case it was the PER-MINUTE limit
            try:
                answer = ask(model, prompt, api_key)
                print(f"[model used: {model}]", file=sys.stderr)
                return answer
            except urllib.error.HTTPError as err:
                if err.code == 429:  # quota reached
                    if attempt == 0:
                        time.sleep(30)  # maybe the per-minute limit: wait a bit
                        continue
                    print(f"[{model}: quota reached, trying next model]", file=sys.stderr)
                    break
                if err.code == 404:  # model does not exist or was retired
                    print(f"[{model}: not found, trying next model]", file=sys.stderr)
                    break
                raise
    sys.exit("All models have reached their free quota. Try again tomorrow.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Usage: python3 gemini_fallback.py "your question"')
    print(ask_with_fallback(" ".join(sys.argv[1:])))
