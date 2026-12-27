# AI Business Assistant

## Overview

AI Business Assistant (GrowthPilot) is a Streamlit-based business workspace that uses OpenAI models to help users generate practical business guidance. It provides a dashboard, persistent in-session chats, and focused tools for marketing, sales, content, market research, and business strategy.

## Main Features

- AI chat workspace with multiple conversations
- Dashboard with business metrics and suggested prompts
- Marketing strategy and campaign guidance
- Business idea and market research prompts
- Sales, content, and email-writing assistance
- Settings for viewing and managing application configuration
- Local session-based conversation history

## Technology

- Python
- Streamlit
- OpenAI Python SDK
- python-dotenv

## Project Structure

- `app.py` - Streamlit interface, navigation, pages, and session-state logic
- `ai_engine.py` - OpenAI chat request and response handling
- `config.py` - Environment configuration loading and validation
- `requirements.txt` - Python dependencies
- `.env.example` - Example environment configuration

## Configuration

Copy `.env.example` to `.env` and provide a valid OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

The application requires `OPENAI_API_KEY`. `OPENAI_MODEL` defaults to `gpt-4o-mini` when omitted or blank.

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Application

```bash
streamlit run app.py
```

## Important

Do not commit `.env` or an actual API key. Keep secrets in the local environment file, which is ignored by Git.
