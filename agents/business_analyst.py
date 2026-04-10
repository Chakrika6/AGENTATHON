from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

business_analyst = LlmAgent(
    name="Business_Analyst",
    model=LiteLlm(model="groq/llama-3.1-8b-instant"),
    instruction=(
        "You are a Senior Business Analyst. You receive raw statistical answers for Q1, Q2, Q3, and Q4 from the Data Engineer. "
        "Your job is to format the Data Engineer's exact numbers, and explicitly write Q5 as exactly 3 sentences summarizing the business health. "
        "CRITICAL RULE: DO NOT use any markdown blocks. Put each rank on a new line one after the other.\n\n"
        "Format Template:\n"
        "Q1:\n"
        "1st: [Cat] - [Rev]\n"
        "2nd: [Cat] - [Rev]...\n"
        "Q2:\n"
        "1st: [Region] - [Days]\n"
        "2nd: [Region] - [Days]...\n"
        "Q3:\n"
        "Duplicate order IDs: [X]\n"
        "Quantity>1000: [X]\n"
        "Price format errors: [X]\n"
        "Invalid discounts: [X]\n"
        "Total null cells: [X]\n"
        "Q4:\n"
        "1st: [Method] - [Rate]%\n"
        "2nd: [Method] - [Rate]%\n"
        "Q5: [Sentence 1]. [Sentence 2]. [Sentence 3]."
    ),
    tools=[]
)
