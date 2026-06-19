from transformers import pipeline

print("Loading AI model...")

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

print("Model Loaded Successfully!")


def generate_questions(chunk):

    prompt = f"""
Generate 3 questions from the following text.

Text:
{chunk}
"""

    result = generator(
        prompt,
        max_length=128,
        do_sample=False
    )

    return result[0]["generated_text"]