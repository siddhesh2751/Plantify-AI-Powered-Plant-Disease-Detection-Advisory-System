from ollama import generate

prompt = """
You are an agricultural expert.
Explain the plant disease clearly and give practical advice to a farmer.
Crop: Pepper
Disease: Bacterial_spot
Cause: Bacteria causing leaf lesions
Treatment: Apply copper fungicide | Remove infected plants
Prevention: Crop rotation | Disease-free seeds
Use simple language, max 5 sentences.
"""

# ✅ Use the model you downloaded
response = generate(model="llama3:latest", prompt=prompt)

print(response)
