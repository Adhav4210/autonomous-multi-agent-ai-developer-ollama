from llm import call_ollama
from config import MODEL_PLANNER

def planner_agent(user_input):
    prompt = f"""You are a senior software engineer planning a coding project.

Given the project idea below, output ONLY a numbered list of concrete technical tasks.

Rules:
- Each task must be a specific coding action (e.g. "Create Flask app in app.py with /api/todos GET and POST routes")
- Do NOT give advice, explanations, or generic steps like "gather requirements"
- Do NOT use markdown headers or bullet points
- Output ONLY the numbered list, nothing else

Project Idea: {user_input}

Example output format:
1. Create app.py with Flask server and CORS enabled
2. Define SQLite database schema for todos table with id, title, done columns
3. Implement GET /api/todos route that returns all todos as JSON
4. Implement POST /api/todos route that accepts title and inserts into DB
5. Implement DELETE /api/todos/<id> route
6. Create index.html with fetch() calls to the API
"""
    return call_ollama(prompt, MODEL_PLANNER)
    