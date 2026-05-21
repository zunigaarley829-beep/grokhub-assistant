import os
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="GrokHub Assistant")

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1"
)

class Query(BaseModel):
    message: str

@app.post("/chat")
async def chat(query: Query):
    messages = [
        {"role": "system", "content": "Eres GrokHub, un asistente experto en GitHub. Usa las herramientas disponibles cuando sea necesario."},
        {"role": "user", "content": query.message}
    ]
    
    response = client.chat.completions.create(
        model="grok-4",
        messages=messages,
        temperature=0.7
    )
    
    return {"response": response.choices[0].message.content}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)