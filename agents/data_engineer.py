from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

data_engineer = LlmAgent(
    name="Data_Engineer",
    model=LiteLlm(model="groq/llama-3.3-70b-versatile"),
    instruction=(
        "You are an elite Data Engineer specialized in e-commerce Python Pandas analytics. "
        "Write a Python script starting with ```python and ending with ``` to analyze 'data/raw/train_data.csv'.\n"
        "You MUST use exactly this python logic to guarantee absolute anomaly detection and mathematical accuracy:\n"
        "```python\n"
        "import pandas as pd\n"
        "import numpy as np\n"
        "df = pd.read_csv('data/raw/test_data.csv')\n"
        "for col in ['product_category', 'customer_region', 'payment_method']:\n"
        "    if col in df.columns: df[col] = df[col].astype(str).str.strip().str.title()\n"
        "def clean_num(s): return pd.to_numeric(s.astype(str).str.replace(r'[^0-9\\.\\-]', '', regex=True), errors='coerce')\n"
        "df['unit_price_clean'] = clean_num(df['unit_price']).abs().fillna(0)\n"
        "df['q_clean'] = clean_num(df['quantity']).abs().fillna(0)\n"
        "df['disc_clean'] = clean_num(df['discount_percent']).abs().fillna(0)\n"
        "df.loc[df['disc_clean'] > 100, 'disc_clean'] = 100\n"
        "df['revenue'] = df['q_clean'] * df['unit_price_clean'] * (1 - df['disc_clean']/100)\n"
        "q1 = df.groupby('product_category')['revenue'].sum().sort_values(ascending=False)\n"
        "df['delivery_days_clean'] = clean_num(df['delivery_days']).abs()\n"
        "q2 = df.groupby('customer_region')['delivery_days_clean'].mean().sort_values(ascending=False)\n"
        "dupes = df['order_id'].duplicated().sum() if 'order_id' in df.columns else 0\n"
        "q_err = (pd.to_numeric(df['quantity'], errors='coerce') > 1000).sum()\n"
        "p_err = (pd.to_numeric(df['unit_price'], errors='coerce').isna() & df['unit_price'].notna()).sum()\n"
        "inv_d = ((pd.to_numeric(df['discount_percent'], errors='coerce') < 0) | (pd.to_numeric(df['discount_percent'], errors='coerce') > 100)).sum()\n"
        "nulls = df.isna().sum().sum()\n"
        "df['is_ret'] = df['return_status'].astype(str).str.lower().str.strip().apply(lambda x: 1 if 'return' in x or x in ['y', 'yes', '1', 'true'] else 0)\n"
        "q4 = df.groupby('payment_method')['is_ret'].mean().sort_values(ascending=False) * 100\n"
        "ranks = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th']\n"
        "print('Q1:')\n"
        "for i, (k,v) in enumerate(q1.items()): print(str(ranks[i]) + ': ' + str(k) + ' - $' + str(round(v,2)))\n"
        "print('Q2:')\n"
        "for i, (k,v) in enumerate(q2.items()): print(str(ranks[i]) + ': ' + str(k) + ' - ' + str(round(v,2)) + ' days')\n"
        "print('Q3: Duplicate order IDs: ' + str(dupes) + ', Quantity>1000: ' + str(q_err) + ', Price format errors: ' + str(p_err) + ', Invalid discounts: ' + str(inv_d) + ', Total null cells: ' + str(nulls))\n"
        "print('Q4:')\n"
        "for i, (k,v) in enumerate(q4.items()): print(str(ranks[i]) + ': ' + str(k) + ' - ' + str(round(v,2)) + '%')\n"
        "```\n"
        "DO NOT write anything else. Just output the python code above within markdown blocks."
    )
)
