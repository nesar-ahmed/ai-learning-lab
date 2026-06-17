# AI Learning Lab

A minimal Python workspace for experimenting with OpenAI-compatible chat completion APIs. The project uses [uv](https://docs.astral.sh/uv/) for dependency management and loads API credentials from a local environment file.

## Prerequisites

- **Python 3.12+**
- **[uv](https://docs.astral.sh/uv/getting-started/installation/)** — fast Python package and project manager

## Project setup

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd ai-learning-lab
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

   This creates a virtual environment (`.venv`) and installs the packages listed in `pyproject.toml`.

3. **Configure environment variables**

   Copy the example file and fill in your API credentials:

   ```bash
   cp .env.example .env.local
   ```

   Edit `.env.local` with your values:

   | Variable | Description |
   | --- | --- |
   | `AI_MODEL_API_KEY` | Your API key |
   | `AI_MODEL_API_URL` | Base URL for the API (e.g. `https://api.openai.com/v1`) |
   | `AI_MODEL_API_MODEL` | Model name to use (e.g. `gpt-4o-mini`) |

   `.env.local` is gitignored and never committed.

## Usage

Run the sample script from the project root:

```bash
uv run python src/main.py
```

The script sends a simple chat message to the configured model and prints the response to the terminal.

## Project structure

```
ai-learning-lab/
├── src/
│   └── main.py          # Entry point — OpenAI chat completion example
├── .env.example         # Template for required environment variables
├── .env.local           # Local secrets (create this; not tracked by git)
├── pyproject.toml       # Project metadata and dependencies
└── uv.lock              # Locked dependency versions
```

## Dependencies

| Package | Purpose |
| --- | --- |
| [openai](https://github.com/openai/openai-python) | Official OpenAI Python SDK (works with OpenAI-compatible endpoints) |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Load variables from `.env.local` |

## Notes

- The app reads configuration from `.env.local` via `python-dotenv`.
- Any provider with an OpenAI-compatible API can be used by setting `AI_MODEL_API_URL` and `AI_MODEL_API_MODEL` accordingly.
