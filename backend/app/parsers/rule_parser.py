import json
import re
from app.services.llm import call_llm

def parse_rule(text: str):

    prompt = f"""
    Convert this rule into structured JSON.

    Rule:
    "{text}"

    Output ONLY valid JSON.
    DO NOT include backticks or explanations.
    """

    response = call_llm(prompt)

    try:
        # 🔥 Remove ```json ``` wrappers
        cleaned = re.sub(r"```json|```", "", response).strip()

        # 🔥 Fix HTML encoding
        cleaned = cleaned.replace("&gt;", ">")

        return json.loads(cleaned)

    except Exception as e:
        return {
            "error": "Parsing failed",
            "raw_output": response
        }