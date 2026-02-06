from ollama import generate

def generate_rag_response(crop, disease, solution):
    """
    Generates farmer-friendly explanation using Llama3.
    """

    prompt = f"""
You are an agricultural expert.

Explain the disease clearly and give practical advice to a farmer in 3–5 sentences.

Crop: {crop}
Disease: {disease}

Cause:
{solution.cause if solution else "Unknown"}

Treatment:
{solution.treatment if solution else "No data available"}

Prevention:
{solution.prevention if solution else "No data available"}

Answer:
"""

    try:
        result = generate(
            model="llama3:latest",
            prompt=prompt,
            temperature=0.2,  # lower temp for factual answers
            max_tokens=500    # more than enough for full explanation
        )
        response = result.strip()

    except Exception as e:
        print("Llama3 error:", e)
        response = (
            f"This disease affects {crop.lower()} crops and can reduce yield if untreated. "
            f"Farmers should remove infected plants early and apply recommended treatments. "
            f"Preventive practices such as crop rotation and disease-free seeds help reduce future outbreaks."
        )

    return response
