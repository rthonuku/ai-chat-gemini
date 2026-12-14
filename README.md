# AI Chat (Gemini)

A command-line chat app built with Python and the Google Gemini API.

## Features
- Interactive chat in the terminal
- API key stored securely in a `.env` file
- Type `quit` to exit

## Setup
1. Clone the repository
2. Create a virtual environment: `python3 -m venv venv`
3. Activate it: `source venv/bin/activate`
4. Install packages: `pip install google-genai python-dotenv`
5. Create a `.env` file containing: `GEMINI_API_KEY=your-key-here`
6. Run: `python3 hello_ai.py`

## What I learned
- Calling an LLM through an API
- Managing secrets with environment variables
- Using Git and GitHub