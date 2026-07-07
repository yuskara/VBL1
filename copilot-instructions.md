You are working in a WSL Ubuntu environment with a local Ollama install.

Project notes:
- Use the local virtual environment at `./.venv`
- Install dependencies with:
  - `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
- Run the app with:
  - `source .venv/bin/activate && python llm.py`
  - or `./.venv/bin/python llm.py`
  - or `./run.sh` if the script is executable
- `ollama` is available locally in WSL and should be reachable from the same shell.

If `python3 llm.py` fails with `ModuleNotFoundError: No module named 'flask'`, the solution is to use the virtual environment Python, not the system Python.
