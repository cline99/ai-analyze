# app.py
import base64
import httpx
import traceback
from openai import OpenAI
from fastapi import FastAPI, File, UploadFile

# Setup OpenAI client
transport = httpx.Client(verify=False)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",  # <-- pass via env in Docker
    http_client=transport
)

app = FastAPI(title="AI Screenshot Analyzer")

def analyze_image_bytes(image_bytes: bytes) -> dict:
    try:
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        completion = client.chat.completions.create(
            model="openai/gpt-4o-mini",   # vision-capable model
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": (
                            "Analyze this screenshot. "
                            "If it contains a coding question, answer it in Python. "
                            "If it contains an MCQ, give the correct option."
                        )},
                        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{image_base64}"}}
                    ]
                }
            ],
            extra_body={"http_options": {"verify": False}}
        )

        result_text = completion.choices[0].message.content.strip()

        return {
            "status": "success",
            "result_text": result_text,
            "raw_response": completion.to_dict()
        }

    except Exception as e:
        return {
            "status": "error",
            "error_message": str(e),
            "traceback": traceback.format_exc()
        }

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    image_bytes = await file.read()
    return analyze_image_bytes(image_bytes)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
