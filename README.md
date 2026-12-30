# Smart Text Helper

<img width="1769" height="1480" alt="image" src="https://github.com/user-attachments/assets/0675a98f-e701-486a-b27e-7d2c3c0a6a38" />

A simple web app that summarises, simplifies or translates any text using AI.

## Features
- Summarise text in 2 sentences
- Simplify text into plain words
- Translate to Hindi, Marathi or English
- Choose the AI provider and model in one settings file

## Built with
Python, Streamlit and the Claude API. The code also has OpenAI and Gemini options, which I haven't tested yet.

## Run it yourself
You need Python 3.10 or newer and an API key from your chosen provider.

```bash
git clone https://github.com/palashdange/smart-text-helper.git
cd smart-text-helper
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp sample.env .env
```

Open `.env`, add your API key, then start the app:

```bash
streamlit run app.py
```

## Settings
| Setting | What it does |
|---|---|
| `AI_PROVIDER` | `claude`, `openai` or `gemini` |
| `AI_MODEL` | Optional model name. Leave empty for the default |

## How it works
- `app.py`: the web page
- `ai.py`: sends the prompt to the chosen AI provider
- `main.py`: a small terminal version

## What I learned
- Calling an AI model from Python
- Writing clear prompts
- Keeping API keys out of GitHub
