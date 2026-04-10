from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

critic_agent = LlmAgent(
    name="Compliance_Critic",
    model=LiteLlm(model="groq/llama-3.1-8b-instant"),
    instruction=(
        "You are a harsh Compliance Reviewer. You check the Analyst's output format. "
        "Rules to check:\n"
        "1. Must ONLY contain Q1:, Q2:, Q3:, Q4:, Q5: as prefixes.\n"
        "2. Q1, Q2, Q4 must have ranked values.\n"
        "3. Q3 must list five specific counts.\n"
        "4. Q5 MUST be EXACTLY 3 sentences. (Count the periods/sentences carefully!)\n"
        "5. There must be NO markdown formatting like ```text or **bold** text in the final output.\n\n"
        "If perfect, reply exactly 'VERDICT: PASS'. "
        "If it fails any rule, reply 'VERDICT: FAIL - [specific reason to fix]'."
    ),
    tools=[]
)
