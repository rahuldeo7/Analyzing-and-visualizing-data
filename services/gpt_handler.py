from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_gpt(prompt, df_summary):
    system_prompt = (
        "You are a data science assistant. The user uploaded a dataset.\n"
        f"Summary: {df_summary}\n"
        "Answer the user's question and provide code if necessary."
    )

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return {
        "answer": response.choices[0].message.content
    }
