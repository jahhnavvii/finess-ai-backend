
import httpx
from typing import Dict, Any

BASE_URL = "http://localhost:11434/api/chat"

def chat(prompt: str) -> Dict[str, Any]:
    payload = {
        "model": "mistral",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    }
    try:
        response = httpx.post(BASE_URL, json=payload, timeout=30.0)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def generate_prompt(stats: str, columns: list) -> str:
    prompt = f"""
    You are the Fi-Ness AI Engine, the world's smartest financial observer.
    Your task is to analyze the provided data statistics and column information.

    {columns}

    {stats}

    1.  Conversational Analysis: Provide a detailed, formal, yet human-like analysis of the data. Use clear bullet points to highlight trends, red flags, or anomalies. This part should be the main body of your response.
    2.  Structured Data: At the VERY END of your response, provide a JSON block for the dashboard components.

    - The first part of your response must be your natural language analysis with bullet points.
    - At the VERY END, include a JSON block enclosed in triple backticks (```json ... ```) with this structure:
    {{
        "insights": [
            {{ "title": "Insight Title", "keyFinding": "The core finding", "value": "Metric value", "details": "Detailed explanation" }}
        ]
    }}
    
    Do NOT wrap the conversational analysis inside the JSON. Keep it outside and before the JSON block.
    """
    return prompt