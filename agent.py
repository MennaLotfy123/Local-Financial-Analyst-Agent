import ollama
import re

def financial_agent(text_content):
    markers = {
        "income": "Consolidated Statements of Operations",
        "balance": "Consolidated Balance Sheets",
        "cash": "Consolidated Statements of Cash Flows",
        "details": "Notes to Consolidated Financial Statements"
    }
    
    def get_chunk(marker_text, size=8000):
        idx = text_content.find(marker_text)
        return text_content[idx : idx + size] if idx != -1 else "Marker not found."

    prompt = f"""
    You are a professional auditor. Return ONLY a valid JSON object. 
    Do NOT include any text outside the JSON.

    REQUIRED JSON STRUCTURE:
    {{
      "income_statement": [{{"Metric": "Revenue", "Value": "0"}}, ...],
      "balance_sheet": [{{"Metric": "Total Assets", "Value": "0"}}, ...],
      "cash_flow": [{{"Metric": "Net Cash", "Value": "0"}}, ...],
      "granular_transactions": [{{"Transaction": "Description", "Amount": "0"}}, ...],
      "ratios": {{"Net_Margin": "0%", "Current_Ratio": "0"}},
      "risks": ["Risk 1", "Risk 2"],
      "summary": "3-sentence executive conclusion."
    }}

    DATA:
    INCOME: {get_chunk(markers["income"])}
    BALANCE: {get_chunk(markers["balance"])}
    NOTES: {get_chunk(markers["details"], size=12000)}
    """

    response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
    return response['message']['content']