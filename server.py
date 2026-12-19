import os
import random
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI(title="mock429")

FAIL_EVERY = int(os.getenv("MOCK429_EVERY", "2"))
FAIL_RATE = float(os.getenv("MOCK429_RATE", "0.0"))
RETRY_AFTER = int(os.getenv("MOCK429_RETRY_AFTER", "1"))
counter = 0


@app.post("/v1/chat/completions")
async def chat_completions(authorization: str | None = Header(default=None)):
    global counter
    counter += 1

    hit_interval = FAIL_EVERY > 0 and (counter % FAIL_EVERY == 0)
    hit_random = FAIL_RATE > 0 and (random.random() < FAIL_RATE)

    if hit_interval or hit_random:
        return JSONResponse(
            status_code=429,
            headers={"Retry-After": str(RETRY_AFTER)},
            content={
                "error": {
                    "message": "Rate limit exceeded (mock429)",
                    "type": "rate_limit_error",
                    "request_number": counter,
                }
            },
        )

    if not authorization:
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    return {
        "id": f"mock429-{counter}",
        "object": "chat.completion",
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": f"OK response #{counter}",
                },
            }
        ],
    }
