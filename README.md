# mock429

Tiny FastAPI mock server that simulates OpenAI-compatible `/v1/chat/completions` responses, `401` auth checks, and `429` rate limits with `Retry-After` headers.

## Run
```bash
pip install -r requirements.txt
uvicorn server:app --reload --port 8000
