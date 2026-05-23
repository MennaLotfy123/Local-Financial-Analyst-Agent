
import pandas as pd
import os

def create_comparison(all_data, base_path):
    # all_data is a list of the JSON results from every PDF
    summary_list = []
    for entry in all_data:
        # Extract just the top-level highlights
        name = entry['name']
        stats = entry['data']
        summary_list.append({
            "Company": name,
            "Revenue": stats.get('income_statement', [{}])[0].get('Value', 0),
            "Net Income": stats.get('income_statement', [{}])[-1].get('Value', 0)
        })
    
    df = pd.DataFrame(summary_list)
    filename = os.path.join(base_path, "Master_Comparison.xlsx")
    df.to_excel(filename, index=False)
    print(f"!!! MASTER COMPARISON CREATED: {filename}")