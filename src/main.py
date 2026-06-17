from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv('.env.local')

def main():
    client = OpenAI(
        api_key=os.getenv("AI_MODEL_API_KEY"),
        base_url=os.getenv("AI_MODEL_API_URL"),
    )

    response = client.chat.completions.create(
        model=os.getenv("AI_MODEL_API_MODEL", "openrouter/free"),
        messages=[
            {"role": "user", "content": "Hello, how are you?"}
        ],
    )
    
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
