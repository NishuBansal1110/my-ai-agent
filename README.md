cd ~/my-ai-agent
cat << 'EOF' > README.md
# My Local AI Agent

A local AI study and coding assistant built for macOS (Apple Silicon), powered by Ollama (`qwen2.5-coder:7b`) and a Flask backend with zero cloud dependency.

## Features
- **Conversational Memory:** Server-side chat history with `/reset` endpoint.
- **Local File Saving:** Save AI responses/code directly to `outputs/` via `/save-file`.
- **PDF Export:** Export notes as downloadable PDFs via `/export-pdf` (`fpdf2`).
- **Simple Web UI:** Lightweight HTML/JS interface (`index.html`).

## Project Structure
```text
my-ai-agent/
├── app.py
├── index.html
├── .gitignore
└── outputs/        # ignored local saves & exports
