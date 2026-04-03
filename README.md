# Backend Setup (FastAPI + UV)
# 1. Create Virtual Environment
YOUR_WORKSPACE_PATH>uv venv

# 2. Activate Environment Windows
YOUR_WORKSPACE_PATH>.venv\Scripts\activate

# 3. Initialize Project
YOUR_WORKSPACE_PATH>uv init .

# 4. Install Dependencies
YOUR_WORKSPACE_PATH>uv add "fastapi[standard]"

YOUR_WORKSPACE_PATH>uv add uvicorn

YOUR_WORKSPACE_PATH>uv add pydantic

# Run the Project
uvicorn app:app --reload

# Run on Custom Host & Port
uvicorn app:app --host 0.0.0.0 --port 5000

