# AI Translator

A Streamlit app that translates English text into a selected language with Gemini. Only submit text that you are comfortable sending to the provider.

[![CI](https://github.com/Sohail-AI-Architect/ai_translator/actions/workflows/ci.yml/badge.svg)](https://github.com/Sohail-AI-Architect/ai_translator/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/Python-155e75) ![Streamlit](https://img.shields.io/badge/Streamlit-155e75)

## What to try

Try a short public sentence and change the target language. The offline checks exercise configuration without sending your input to a provider.

[Inspect CI runs](https://github.com/Sohail-AI-Architect/ai_translator/actions)

## Local configuration

Set `GEMINI_API_KEY` in the server environment. For development, copy
`.env.example` to `.env` from the repository root and fill in the local
copy only. A process environment variable takes precedence. Keep the tracked
template empty and use a separate key for each deployment.

## Offline checks

Run these commands at the repository root in a fresh Python 3.12 environment on Linux.
The dependency install uses the package index. Tests use fake provider responses
and require no API key.

```bash
python scripts/check_hygiene.py
python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.txt
python -m ruff check app.py scripts tests
python -m pytest -q --disable-socket --allow-unix-socket
```

The hygiene check reads the Git index. Stage the intended files before running it.
If a key has ever been public, revoke it at the provider and review its usage.
