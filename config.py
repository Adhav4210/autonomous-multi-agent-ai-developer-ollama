# ── Model Configuration ────────────────────────────────────────────
# Change these to any model you have pulled in Ollama
# Run 'ollama list' in terminal to see available models

MODEL_PLANNER   = "llama3"   # Plans technical tasks
MODEL_ARCHITECT = "llama3"   # Designs file structure as JSON
MODEL_CODER     = "llama3"   # Writes code per file
MODEL_DEBUGGER  = "llama3"   # Fixes errors in generated code

# ── Ollama Settings ────────────────────────────────────────────────
OLLAMA_URL      = "http://localhost:11434/api/generate"
OLLAMA_TIMEOUT  = 180        # Seconds before request times out
OLLAMA_RETRIES  = 3          # Number of retry attempts on failure

# ── Generation Settings ────────────────────────────────────────────
TEMPERATURE     = 0.2        # 0.0 = deterministic, 1.0 = creative
MAX_TOKENS      = 2048       # Max tokens per LLM response
TOP_P           = 0.9        # Nucleus sampling threshold

# ── Executor Settings ──────────────────────────────────────────────
RUN_TIMEOUT     = 15         # Seconds before killing app.py process
MAX_DEBUG_TRIES = 3          # How many times to retry fixing errors

# ── Project Settings ───────────────────────────────────────────────
OUTPUT_DIR      = "."        # Where generated files are saved
MAIN_FILE       = "app.py"   # Entry point file always generated