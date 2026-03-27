from llm import call_ollama
from config import MODEL_CODER
import os

def clean_code(raw: str) -> str:
    """Strip markdown fences and leading explanation lines."""
    lines = raw.strip().splitlines()
    cleaned = [l for l in lines if not l.strip().startswith("```")]
    for i, line in enumerate(cleaned):
        if line.startswith((
            "import ", "from ", "#!", "#",
            "class ", "def ", "app", "@",
            "flask", "Flask", "const", "var",
            "let", "<!DOCTYPE", "<html",
        )):
            return "\n".join(cleaned[i:])
    return "\n".join(cleaned)

def coder_agent(architecture: str, file_path: str, file_desc: str) -> str:
    """
    Generate code for a single file based on architecture + file info.

    Args:
        architecture (str): Full JSON architecture from architect agent
        file_path    (str): Path of the file to generate e.g. "app.py"
        file_desc    (str): Description of what this file should do
    Returns:
        str: Clean code for the file
    """

    ext = os.path.splitext(file_path)[1].lower()
    language_hint = {
        ".py":   "Python. Use Flask for backend, SQLite with sqlite3 module for database.",
        ".html": "HTML5 with vanilla JavaScript. Use fetch() for API calls. No frameworks.",
        ".txt":  "Plain text. One dependency per line. No versions unless critical.",
        ".js":   "Vanilla JavaScript. No frameworks unless specified.",
        ".css":  "Plain CSS3. Clean and minimal.",
    }.get(ext, "Plain text.")

    prompt = f"""You are an expert software developer. Write the complete code for ONE file only.

File to generate: {file_path}
Purpose: {file_desc}
Language: {language_hint}

Full project architecture for context:
{architecture}

Rules:
- Output ONLY raw code. Absolutely no markdown, no backticks, no ``` fences.
- No explanations, no comments like "here is the code", no preamble.
- No placeholder code like # TODO or pass, write the full working implementation.
- If it is app.py, always include if __name__ == "__main__": app.run(debug=True)
- If it is requirements.txt, output only package names one per line, no versions.
- If it is an HTML file, include complete working HTML with embedded JS using fetch().
- Start your output immediately with the first line of code.
"""

    raw = call_ollama(prompt, MODEL_CODER)

    if not raw or not raw.strip():
        print(f"   ⚠️  LLM returned empty output for {file_path}")
        return ""

    code = clean_code(raw)

    # Auto save the file
    os.makedirs(os.path.dirname(file_path) if os.path.dirname(file_path) else ".", exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(code)

    return code