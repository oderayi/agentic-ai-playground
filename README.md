Run these in an empty project diretory (see uv as npm for python):
uv init   # initiates a new uv project - it also initiates git repo
uv venv   # creates a python virtual environment in the project
source .venv/bin/activate # activate the virtual environment
uv add langchain langchain-core langgraph langchain-openai langchain-anthropic python-dotenv # add project dependencies
uv run main.py # run main.py
uv run python -m app.with_openai.hello # to add repo root to sys.path and fix local import issues
