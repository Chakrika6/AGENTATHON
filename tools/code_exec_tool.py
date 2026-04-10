import sys
import io
import traceback
from google.adk.tools import FunctionTool

def execute_python_code(code: str) -> str:
    """
    Executes raw Python code to handle unknown datasets.
    
    HOW IT WORKS (For Beginners):
    This function is the "keyboard" that we grant to our Data Engineer AI.
    Instead of the AI just talking to us, we allow it to write its own custom Python script.
    Every time it writes a script, this function catches that text, secretly runs it on your computer,
    and returns the outputs (or errors!) back to the AI's brain so it can learn and adjust!
    """
    
    # 1. We need to "trick" the computer. 
    # Usually, when a python script uses `print()`, it shows up on your hackathon terminal screen.
    # We want to capture that text so we can give it back to the AI directly.
    old_stdout = sys.stdout
    redirected_output = sys.stdout = io.StringIO()
    
    try:
        # 2. Pre-loading Superpowers for the AI
        # The AI doesn't know what libraries are installed on your computer.
        # We automatically import pandas (for spreadsheets) and numpy (for math) 
        # so the AI can use them immediately without having to write import statements.
        import pandas as pd
        import numpy as np
        
        # 3. Create a safe "sandbox" environment where variables live
        sandbox_env = {'pd': pd, 'np': np}
        
        # 4. EXECUTE THE AI'S CODE! 
        # `exec()` is a native python function that takes a string of text and literally runs it as real software.
        exec(code, sandbox_env)
        
        # 5. Restore the terminal screen back to normal
        sys.stdout = old_stdout
        
        # 6. Grab whatever the AI's script `print()`-ed out
        out_val = redirected_output.getvalue()
        
        # 7. Check if the AI wrote a bad script that didn't output anything.
        if not out_val.strip():
            # If nothing printed, we politely inform the AI so it knows it needs to use `print()`
            return "Code executed successfully, but produced no print output."
            
        # 8. Return the actual successful output directly to the AI's memory
        return f"Execution successful. Output:\n{out_val}"
        
    except Exception as e:
        # WHAT HAPPENS IF THE AI WRITES BROKEN CODE?
        # We catch the red error text (Traceback) before it crashes the whole system.
        sys.stdout = old_stdout
        error_msg = traceback.format_exc()
        
        # We feed the exact error message back into the AI.
        # Because we told the AI (in data_agent.py) to "Read the error, rewrite your python code immediately",
        # the AI will read this error message, realize what it did wrong, and try again autonomously!
        return (f"Error executing code. Fix your script and run it again.\n"
                f"Traceback:\n{error_msg}")

# Wrap our custom function into Google ADK's native "FunctionTool" wrapper
# This allows the Google ADK Framework to securely plug our keyboard into the AI agent.
python_exec_tool = FunctionTool(execute_python_code)
