import os
from dotenv import load_dotenv

load_dotenv()


def ask_claude(prompt, model):
    import anthropic
    response = anthropic.Anthropic().messages.create(
        model=model,
        max_tokens=16000,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(b.text for b in response.content if b.type == "text")


def ask_openai(prompt, model):
    from openai import OpenAI
    response = OpenAI().responses.create(model=model, input=prompt)
    return response.output_text


def ask_gemini(prompt, model):
    from google import genai
    client = genai.Client()
    response = client.interactions.create(model=model, input=prompt)
    return response.output_text


# provider name: (function to call, default model)
PROVIDERS = {
    "claude": (ask_claude, "claude-haiku-5-5"),
    "openai": (ask_openai, "gpt-6-luna"),
    "gemini": (ask_gemini, "gemini-3.8-flash"),
}


def ask_ai(prompt):
    name = os.getenv("AI_PROVIDER", "claude").strip().lower()
    if name not in PROVIDERS:
        raise SystemExit(f"AI_PROVIDER must be one of: {', '.join(PROVIDERS)}")
    ask, default_model = PROVIDERS[name]
    model = os.getenv("AI_MODEL", "").strip() or default_model
    return ask(prompt, model)