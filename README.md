# Ollama Flask LLM Interface

This project lets you query an LLM from a web interface using the local Ollama CLI.

## Requirements

- Python 3
- Ollama CLI (`ollama`)
- The `qwen2.5-coder:3b` model installed in Ollama

## Installation

1. Create and activate a virtual environment:

```bash
cd /home/ubuntu/VBL1
python3 -m venv .venv
source .venv/bin/activate
```

2. Install the Python dependencies:

```bash
pip install -r requirements.txt
```

3. If `ollama` is not installed, install it or make sure the `ollama` command is available in your shell.

4. Pull the model you want to use:

```bash
ollama pull qwen2.5-coder:3b
```

## Running

Start the app from the project root:

```bash
cd /home/ubuntu/VBL1
source .venv/bin/activate
python llm.py
```

Or run it directly with the virtual environment Python:

```bash
cd /home/ubuntu/VBL1
./.venv/bin/python llm.py
```

If `run.sh` is executable, you can also start the app with:

```bash
cd /home/ubuntu/VBL1
./run.sh
```

Then open your browser at `http://localhost:5000`.

## Notes

- The web interface includes a model selector. You can choose `qwen2.5:7b`, `qwen2.5-coder:3b`, or another supported model.
- The app sends model, system instructions, and prompt data to `llm.py`, which forwards the request to Ollama.
- `requirements.txt` includes `Flask` so the app can run as a local web service.
