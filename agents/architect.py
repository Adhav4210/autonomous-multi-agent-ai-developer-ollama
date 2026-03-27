from llm import call_ollama
from config import MODEL_ARCHITECT

def architect_agent(tasks: str) -> str:
    """
    Generate a JSON file manifest based on planned tasks.

    Args:
        tasks (str): Numbered task list from planner agent
    Returns:
        str: Raw JSON string with file structure
    """

    prompt = f"""You are a software architect. Given the tasks below, output ONLY a valid JSON object describing the project file structure.

Rules:
- Output ONLY raw JSON. No markdown, no backticks, no explanation, no extra text.
- Every file must have a "path" and "description" field.
- Keep it simple: 3-6 files max.
- Use Python (Flask) for backend, plain HTML/JS for frontend.
- Always include a requirements.txt file.
- The main entry point must always be named app.py.

Tasks:
{tasks}

Output this exact JSON structure:
{{
  "project_name": "todo_app",
  "tech_stack": {{
    "backend": "Flask (Python)",
    "frontend": "HTML + Vanilla JS",
    "database": "SQLite"
  }},
  "files": [
    {{
      "path": "app.py",
      "description": "Main Flask server with all API routes and SQLite connection"
    }},
    {{
      "path": "templates/index.html",
      "description": "Frontend HTML page with JS fetch() calls to the API"
    }},
    {{
      "path": "requirements.txt",
      "description": "Python dependencies: flask, flask-cors"
    }}
  ]
}}
"""

    response = call_ollama(prompt, MODEL_ARCHITECT)

    if not response or not response.strip():
        print("   ⚠️  Architect returned empty response.")
        return ""

    # Strip markdown fences if model ignores instructions
    cleaned = response.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        cleaned = "\n".join(lines[1:-1])

    return cleaned