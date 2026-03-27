from llm import call_ollama
from config import MODEL_DEBUGGER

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

def debug_agent(error: str, code: str) -> str:
    """
    Fix broken Python code given an error message.

    Args:
        error (str): The stderr/traceback from running the code
        code  (str): The current broken code
    Returns:
        str: Fixed clean code ready to write to file
    """

    prompt = f"""You are an expert Python debugger. Fix the code below based on the error.

Error:
{error}

Broken Code:
{code}

Rules:
- Output ONLY the complete corrected code.
- No markdown, no backticks, no ``` fences.
- No explanations, no preamble like "here is the fixed code".
- Do NOT remove any existing functionality while fixing.
- Do NOT add placeholder code like # TODO or pass.
- Always include if __name__ == "__main__": app.run(debug=True) at the end.
- Fix ONLY what the error says, keep everything else exactly the same.
- Start your output immediately with the first line of code.

Common fixes to apply:
- If SyntaxError on line 1: remove all ``` markdown lines from the code.
- If ModuleNotFoundError: add the missing import at the top.
- If IndentationError: fix the indentation of that line.
- If NameError: define or import the missing variable/function.
- If TypeError: fix the function call arguments or type mismatch.
"""

    raw = call_ollama(prompt, MODEL_DEBUGGER)

    if not raw or not raw.strip():
        print("   ⚠️  Debugger returned empty output. Keeping original code.")
        return code

    fixed = clean_code(raw)

    if len(fixed.splitlines()) < 3:
        print("   ⚠️  Debugger output too short, likely bad response. Keeping original.")
        return code

    return fixed