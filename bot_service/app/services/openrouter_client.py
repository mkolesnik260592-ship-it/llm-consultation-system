import httpx
from app.core.config import settings



async def call_openrouter(prompt: str) -> str:
    async with httpx.AsyncClient() as client:
        url = f"{settings.OPENROUTER_BASE_URL}/chat/completions"
        headers = {
            "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        }
        json_data = {
            "model": settings.OPENROUTER_MODEL,
            "messages": [{"role": "user", "content": prompt}],
        }
        response = await client.post(url, headers=headers, json=json_data)
        if response.status_code != 200:
            raise ValueError(f"OpenRouter error {response.status_code}: {response.text}")
        data = response.json()
        return data["choices"][0]["message"]["content"]
