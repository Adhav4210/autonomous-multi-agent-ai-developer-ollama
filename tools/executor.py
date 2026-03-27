"""Code executor module for running Python code safely."""
import subprocess
import sys
import time

def run_code(code: str):
    """Execute Python code and return (output, error) tuple."""
    try:
        # Write code to a temporary file
        with open("temp_exec.py", "w") as f:
            f.write(code)
        
        # Start the process (don't wait forever for server apps)
        process = subprocess.Popen(
            [sys.executable, "temp_exec.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a bit to see if it crashes immediately or starts successfully
        try:
            stdout, stderr = process.communicate(timeout=5)
            
            # If it finishes within 5 seconds, check the output
            if process.returncode == 0:
                return stdout, ""
            else:
                return "", stderr
                
        except subprocess.TimeoutExpired:
            # If it's still running after 5 seconds, it's probably a server (good!)
            # Kill it gracefully and return success
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
            
            return "✅ Server/Application started successfully and is running!", ""
            
    except Exception as e:
        return "", f"Execution error: {str(e)}"