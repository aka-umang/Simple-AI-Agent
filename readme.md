# AI Simple Assistant

A simple AI-powered personal assistant built using Python, Ollama, and an OpenAI-compatible API.

## Features
- Local LLM integration using Ollama
- OpenAI-compatible API client
- Tool/function calling
- Current date and time retrieval
- Environment-based configuration

## Tech Stack
- Python
- Ollama
- OpenAI Python SDK
- dotenv

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Ai-Simple-Assistant
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate it:

   ```bash
   .venv/Scripts/activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file and configure your model:

   ```env
   MODEL_NAME=qwen3:4b
   ```

7. Make sure Ollama is running and the required model is available:

   ```bash
   ollama pull qwen3:4b
   ```

8. Run the assistant:

   ```bash
   python simple_ai_assistant.py
   ```

## Note
Ollama must be installed separately and running locally.
