# --- ADK IMPORTS ---
from google.adk.agents import SequentialAgent

# --- SUB-AGENT IMPORTS ---
# We use relative imports (the dots before 'agents') so the ADK loader understands 
# these files are located inside our local project folder.
from .agents.data_engineer import data_engineer
from .agents.business_analyst import business_analyst
from .agents.compliance_critic import critic_agent

# ==========================================
# THE ORCHESTRATOR (THE BOSS)
# ==========================================
# Google ADK natively searches for a variable exactly named "root_agent".
# Instead of writing a complex python 'while' loop, we use the ADK "SequentialAgent".
# The SequentialAgent is essentially an Office Manager. It takes an objective (your prompt)
# and passes the work down the 'sub_agents' assembly line in exact order.
root_agent = SequentialAgent(
    name="Healthcare_Orchestrator",
    
    # 1. First, the Data Engineer builds a custom script to clean the data.
    # 2. Next, the Analyst reads the cleaned data and writes a clinical report.
    # 3. Finally, the Critic reads the report and fact-checks it.
    sub_agents=[data_engineer, business_analyst, critic_agent]
)
