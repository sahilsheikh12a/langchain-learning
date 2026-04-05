# Contributing

Thanks for your interest in contributing! This is a LangChain learning repository and contributions are welcome.

## How to Contribute

1. **Fork** the repository
2. **Clone** your fork
   ```bash
   git clone https://github.com/your-username/langchain-models.git
   cd langchain-models
   ```
3. **Create a branch** for your changes
   ```bash
   git checkout -b feature/your-topic
   ```
4. **Set up the environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
5. **Add your `.env`** with your `OPENAI_API_KEY` (see `.env.example`)
6. **Make your changes** and test them
7. **Commit** with a clear message
   ```bash
   git commit -m "add: example for XYZ"
   ```
8. **Push** and open a Pull Request

## What You Can Contribute

- New LangChain examples (agents, memory, RAG, tools, etc.)
- Improvements to existing scripts
- Bug fixes
- Better comments or explanations in code

## Guidelines

- Keep each script focused on one concept
- Follow the existing folder naming convention (e.g. `5.Agents/`, `8.RAG/`)
- Do not commit your `.env` file or any API keys
- Keep dependencies in `requirements.txt` up to date

## Questions?

Open an issue and I'll get back to you.
