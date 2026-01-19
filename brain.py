from typing import Dict
from file_parser import parse_file
from insight_engine import generate_insights

print(" brain.py loaded")

from ollama_client import chat, generate_prompt

def run_chat_ai(query: str) -> Dict:

    response = chat(query)
    if isinstance(response, dict) and "error" in response:
        return {"answer": "Error contacting model", "error": response["error"]}
    answer = response.get("message", response)
    return {"answer": answer, "confidence": 0.9, "risk": "low"}

def analyze_uploaded_file(file_path: str) -> Dict:

    parsed = parse_file(file_path)
    df = parsed["dataframe"]
    metadata = parsed["metadata"]

    stats_summary = df.describe().to_string()

    from ollama_client import chat, generate_prompt
    prompt = generate_prompt(stats_summary, metadata["columns"])
    model_raw_response = chat(prompt)

    content = ""
    if "message" in model_raw_response:
        content = model_raw_response["message"].get("content", "")
    elif "error" in model_raw_response:
        return {"status": "error", "message": model_raw_response["error"]}

    import json
    import re
    try:
        json_match = re.search(r'\{.*\}', content, re.DOTALL)
        if json_match:
            observation = content[:json_match.start()].strip()

            if not observation:
                observation = content

            try:
                insights_data = json.loads(json_match.group())
                insights = insights_data.get("insights", [])
            except:
                insights = []

            return {
                "status": "ok",
                "observation": observation,
                "insights": insights,
                "metadata": metadata,
                "chart_data": df.head(50).to_dict(orient='records')
            }
    except Exception:
        pass

    return {
        "status": "ok",
        "observation": content,
        "insights": [],
        "metadata": metadata,
        "chart_data": df.head(50).to_dict(orient='records')
    }