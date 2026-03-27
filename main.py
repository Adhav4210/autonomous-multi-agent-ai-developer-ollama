import json
import os
from agents.planner import planner_agent
from agents.architect import architect_agent
from agents.coder import coder_agent
from agents.debugger import debug_agent
from tools.executor import run_code
from config import MAX_DEBUG_TRIES, MAIN_FILE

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

def write_file(path: str, content: str):
    """Create directories if needed and write file."""
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    with open(path, "w") as f:
        f.write(content)
    print(f"   📄 Written: {path}")

def preview(code: str, lines: int = 10):
    """Print first N lines of code for quick sanity check."""
    preview_lines = code.splitlines()[:lines]
    print("\n".join(preview_lines))
    if len(code.splitlines()) > lines:
        print(f"   ... ({len(code.splitlines()) - lines} more lines)")

def run_system(user_idea: str):
    # ── Step 1: Plan ──────────────────────────────────────────────
    print("\n🧠 Planning...")
    tasks = planner_agent(user_idea)
    if not tasks or not tasks.strip():
        print("❌ Planner returned empty output. Exiting.")
        return
    print(tasks)

    # ── Step 2: Architect ─────────────────────────────────────────
    print("\n🏗️  Designing...")
    architecture_raw = architect_agent(tasks)
    if not architecture_raw or not architecture_raw.strip():
        print("❌ Architect returned empty output. Exiting.")
        return
    print(architecture_raw)

    # Parse JSON from architect
    try:
        architecture = json.loads(architecture_raw)
        files = architecture["files"]
        print(f"\n✅ Architecture parsed: {len(files)} files to generate")
        for f in files:
            print(f"   - {f['path']}: {f['description']}")
    except (json.JSONDecodeError, KeyError) as e:
        print(f"❌ Failed to parse architect JSON: {e}")
        print("Raw output was:", architecture_raw)
        return

    # ── Step 3: Code each file ────────────────────────────────────
    print("\n💻 Coding...")
    all_code = {}
    for file_info in files:
        file_path = file_info["path"]
        file_desc = file_info["description"]
        print(f"\n   🔨 Generating: {file_path}")
        raw_code = coder_agent(architecture_raw, file_path, file_desc)
        if not raw_code or not raw_code.strip():
            print(f"   ⚠️  Coder returned empty output for {file_path}, skipping.")
            continue
        code = clean_code(raw_code)
        all_code[file_path] = code
        write_file(file_path, code)
        print(f"   👀 Preview of {file_path}:")
        preview(code)

    if MAIN_FILE not in all_code:
        print(f"❌ {MAIN_FILE} was not generated. Cannot run. Exiting.")
        return

    # ── Step 4: Run + Debug loop ──────────────────────────────────
    current_code = all_code[MAIN_FILE]
    for i in range(MAX_DEBUG_TRIES):
        print(f"\n▶️  Run Attempt {i+1}/{MAX_DEBUG_TRIES}")
        out, err = run_code(current_code)
        if not err:
            print("✅ SUCCESS OUTPUT:\n", out)
            print("\n🎉 Project generated successfully!")
            print("📁 Files created:")
            for path in all_code:
                print(f"   - {path}")
            break
        print("❌ Error:\n", err)
        if i == MAX_DEBUG_TRIES - 1:
            print("🚨 Max retries reached. Could not fix the code automatically.")
            print("💡 Check app.py manually. Last error was:")
            print(err)
            break
        print(f"🔧 Debugging... (attempt {i+1})")
        raw_fixed = debug_agent(err, current_code)
        if not raw_fixed or not raw_fixed.strip():
            print("❌ Debugger returned empty output. Stopping.")
            break
        current_code = clean_code(raw_fixed)
        write_file(MAIN_FILE, current_code)
        print(f"   👀 Preview of fixed {MAIN_FILE}:")
        preview(current_code)

if __name__ == "__main__":
    idea = input("Enter your project idea: ")
    run_system(idea)