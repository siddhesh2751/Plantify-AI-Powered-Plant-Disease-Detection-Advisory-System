import subprocess

def generate_advice(solution, crop, disease):
    prompt = f"""
You are an agricultural expert.

Crop: {crop}
Disease: {disease}

Cause:
{solution.cause}

Treatment:
{solution.treatment}

Prevention:
{solution.prevention}

Explain the disease in simple farmer-friendly language and
give step-by-step actionable advice.
"""

    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt,
        text=True,
        capture_output=True
    )

    return result.stdout.strip()
