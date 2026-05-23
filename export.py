import pandas as pd
import json
import re
import os
import subprocess
from openpyxl.styles import Font, Alignment, PatternFill

def to_excel(json_str, output_name):
    try:
        # JSON Cleaning Logic
        match = re.search(r'(\{.*\}|\[.*\])', json_str, re.DOTALL)
        if not match:
            print("!!! AI error: Could not parse JSON data.")
            return
        
        data = json.loads(match.group().replace("'", '"'))
        
        base_path = os.path.dirname(os.path.abspath(__file__))
        filename = os.path.join(base_path, f"{output_name}.xlsx")
        
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # 1. Main Tables
            df_inc = pd.DataFrame(data.get('income_statement', []))
            df_bal = pd.DataFrame(data.get('balance_sheet', []))
            df_csh = pd.DataFrame(data.get('cash_flow', []))
            df_ledger = pd.DataFrame(data.get('granular_transactions', []))
            df_risk = pd.DataFrame({"Critical Risks": data.get('risks', [])})
            df_summary = pd.DataFrame([{"Final Executive Conclusion": data.get('summary', "")}])

            # Vertical Stacking Logic
            df_inc.to_excel(writer, index=False, startrow=2, startcol=1, sheet_name='Executive Dashboard')
            
            r_bal = 2 + len(df_inc) + 4
            df_bal.to_excel(writer, index=False, startrow=r_bal, startcol=1, sheet_name='Executive Dashboard')
            
            r_csh = r_bal + len(df_bal) + 4
            df_csh.to_excel(writer, index=False, startrow=r_csh, startcol=1, sheet_name='Executive Dashboard')
            
            r_led = r_csh + len(df_csh) + 4
            df_ledger.to_excel(writer, index=False, startrow=r_led, startcol=1, sheet_name='Executive Dashboard')
            
            r_risk = r_led + len(df_ledger) + 4
            df_risk.to_excel(writer, index=False, startrow=r_risk, startcol=1, sheet_name='Executive Dashboard')
            
            r_sum = r_risk + len(df_risk) + 4
            df_summary.to_excel(writer, index=False, startrow=r_sum, startcol=1, sheet_name='Executive Dashboard')

            # --- ELEGANT STYLING ---
            ws = writer.sheets['Executive Dashboard']
            navy = "1F4E78"
            title_font = Font(size=14, bold=True, color=navy)
            
            headers = {
                "B1": "I. INCOME STATEMENT",
                f"B{r_bal-1}": "II. BALANCE SHEET",
                f"B{r_csh-1}": "III. CASH FLOW",
                f"B{r_led-1}": "IV. TRANSACTIONAL BREAKDOWN (GRANULAR)",
                f"B{r_risk-1}": "V. RISK ASSESSMENT",
                f"B{r_sum-1}": "VI. EXECUTIVE SUMMARY"
            }
            
            for cell, text in headers.items():
                ws[cell] = text
                ws[cell].font = title_font

            # Explanations Column
            ws['F3'] = "EXPLANATORY NOTES:"
            ws['F4'] = "This report was generated locally via your Local Financial Agent. Summary entries above have been broken down into granular transactions in Section IV for full auditability."
            ws['F4'].alignment = Alignment(wrap_text=True)
            ws.column_dimensions['B'].width = 50
            ws.column_dimensions['F'].width = 40

        print(f"!!! SUCCESS: Professional file created at {filename}")
        subprocess.run(['explorer', '/select,', os.path.normpath(filename)])
        os.startfile(filename) 

    except Exception as e:
        print(f"!!! Export Error: {e}")