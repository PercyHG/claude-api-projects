import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

def main():
    mensaje = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": "Hola Claude. Explícame en 2 oraciones qué es un entorno virtual en Python."
            }
        ]
    )
    print(mensaje.content[0].text)

if __name__ == "__main__":
    main()