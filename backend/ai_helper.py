import os

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


def analyze_task(task_description: str):
    """
    Analyze a task using AI.
    Falls back to rule-based output if API key or SDK is unavailable.
    """

    api_key = os.getenv("OPENAI_API_KEY")

    # 🔹 FALLBACK MODE (NO API KEY / DEMO SAFE)
    if not api_key or OpenAI is None:
        return {
            "steps": [
                "Understand the task clearly",
                "Break the task into smaller steps",
                "Estimate time and resources",
                "Execute step by step",
                "Review and finalize"
            ],
            "priority": "Medium",
            "note": "AI fallback mode (no API key used)",
            "original_task": task_description
        }

    # 🔹 AI MODE
    try:
        client = OpenAI(api_key=api_key)

        prompt = f"""
You are a helpful task planning assistant.

Task:
{task_description}

Return:
1. A short list of clear steps
2. Priority (Low / Medium / High)

Respond in plain text.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.4
        )

        return {
            "analysis": response.choices[0].message.content,
            "original_task": task_description
        }

    except Exception as e:
        # 🔹 HARD FAIL SAFE
        return {
            "steps": [
                "Define requirements",
                "Split work into phases",
                "Execute carefully",
                "Validate results"
            ],
            "priority": "Medium",
            "error": str(e),
            "note": "AI error fallback",
            "original_task": task_description
        }