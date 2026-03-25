"""
Gemini REST API Client — robust & safe version
"""
import requests
import time
from typing import List

GEMINI_API_BASE = "https://generativelanguage.googleapis.com/v1beta"


class GeminiClient:
    def __init__(self, api_key: str, model: str = "gemini-flash-latest"):
        # ✅ CLEAN API KEY (fix your exact bug)
        if api_key and api_key.startswith("GEMINI_API_KEY="):
            api_key = api_key.split("=", 1)[1]

        self.api_key = api_key.strip()
        self.model = model

        print("✅ Gemini API Key Loaded:", self.api_key[:10], "...")

    def _request_with_retry(self, method: str, url: str, **kwargs) -> requests.Response:
        max_retries = 5
        base_delay = 2

        for i in range(max_retries):
            try:
                resp = requests.request(method, url, **kwargs)

                if resp.status_code == 429:
                    import random
                    delay = base_delay * (2 ** i) + random.uniform(0, 1)
                    print(f"⚠️ Rate limited (429). Retrying in {delay:.1f}s...")
                    time.sleep(delay)
                    continue

                resp.raise_for_status()
                return resp

            except requests.exceptions.RequestException as e:
                print(f"❌ Request failed (attempt {i+1}):", str(e))
                time.sleep(base_delay)

        raise Exception("❌ Max retries exceeded")

    # ── Text Generation ──────────────────────────────────────────────
    def generate(self, prompt: str, temperature: float = 0.1) -> str:
        url = f"{GEMINI_API_BASE}/models/{self.model}:generateContent?key={self.api_key}"

        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature}
        }

        resp = self._request_with_retry("POST", url, json=payload, timeout=60)
        data = resp.json()

        return data["candidates"][0]["content"]["parts"][0]["text"]

    # ── Single Embedding ─────────────────────────────────────────────
    def embed(self, text: str, task_type: str = "RETRIEVAL_DOCUMENT") -> List[float]:
        url = f"{GEMINI_API_BASE}/models/gemini-embedding-001:embedContent?key={self.api_key}"

        payload = {
            "model": "models/gemini-embedding-001",
            "content": {"parts": [{"text": text}]},
            "taskType": task_type
        }

        resp = self._request_with_retry("POST", url, json=payload, timeout=60)
        data = resp.json()

        return data["embedding"]["values"]

    # ── Batch Embeddings ─────────────────────────────────────────────
    def embed_batch(self, texts: List[str], task_type: str = "RETRIEVAL_DOCUMENT") -> List[List[float]]:
        batch_size = 50  # safer batch size
        all_embeddings = []

        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]

            url = f"{GEMINI_API_BASE}/models/gemini-embedding-001:batchEmbedContents?key={self.api_key}"

            requests_payload = [
                {
                    "model": "models/gemini-embedding-001",
                    "content": {"parts": [{"text": text}]},
                    "taskType": task_type
                }
                for text in batch
            ]

            payload = {"requests": requests_payload}

            resp = self._request_with_retry("POST", url, json=payload, timeout=60)
            data = resp.json()

            all_embeddings.extend([e["values"] for e in data["embeddings"]])

        return all_embeddings

    # ── Health Check ─────────────────────────────────────────────────
    def health_check(self) -> bool:
        try:
            result = self.generate("Say OK", temperature=0.0)
            return bool(result.strip())
        except Exception as e:
            print("❌ Health check failed:", e)
            return False