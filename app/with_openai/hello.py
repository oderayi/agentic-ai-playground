import dotenv
from openai import OpenAI, OpenAIError

from config import settings

dotenv.load_dotenv()

client = None
prompt = (
    "Hello, what is your name and what can you do? What's your knowledge cut-off date?"
)


class ClientInitError(Exception):
    pass


def main():
    try:
        initClient()
        if client is None:
            raise ClientInitError("failed to initialize client")
        if settings.use_openrouter:
            response = client.chat.completions.create(
                model=settings.model, messages=[{"role": "user", "content": prompt}]
            )
            print(f"\n{response.choices[0].message.content}\n")
        else:
            response = client.responses.create(model=settings.model, input=prompt)
            print(f"\n{response.output_text}\n")
    except (ClientInitError, ValueError, OpenAIError) as e:
        print(f"error occurred: {e}")


def initClient():
    global client
    if client is None:
        if settings.use_openrouter is True and settings.openrouter_api_key is not None:
            print("Using OpenRouter")
            client = OpenAI(
                api_key=settings.openrouter_api_key.get_secret_value(),
                base_url="https://openrouter.ai/api/v1",
            )
        elif settings.use_openrouter is False and settings.openai_api_key is not None:
            print("Using OpenAI")
            client = OpenAI(api_key=settings.openai_api_key.get_secret_value())
        else:
            raise ValueError("invalid config, model provider api keys missing")


if __name__ == "__main__":
    main()
