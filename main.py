import os
import ingest
import agent
import export
import ollama

# 1. Absolute Path Setup
base_path = os.path.dirname(os.path.abspath(__file__))
input_folder = os.path.join(base_path, "my_documents")

if not os.path.exists(input_folder):
    os.makedirs(input_folder)
    print(f"Created folder at: {input_folder}. Please drop your PDFs there!")

# 2. Process PDF Files into Excel
pdf_files = [f for f in os.listdir(input_folder) if f.lower().endswith('.pdf')]

last_extracted_text = "" 

if not pdf_files:
    print(f"No PDFs found in {input_folder}")
else:
    for file_name in pdf_files:
        print(f"\n--- Processing: {file_name} ---")
        path_to_pdf = os.path.join(input_folder, file_name)
        base_name = os.path.splitext(file_name)[0]
        
        # Step 1: Read PDF
        last_extracted_text = ingest.extract_text(path_to_pdf)
        
        # Step 2: Agent Analysis (Deterministic Extraction)
        print("AI is extracting summary data and breaking down granular transactions...")
        ai_json = agent.financial_agent(last_extracted_text)
        
        # Step 3: Professional Export (Elegant Styling & Auto-Open)
        export.to_excel(ai_json, base_name)

    # 3. Start the Hybrid Multilingual Chatbot
    print("\n" + "="*50)
    print("FINANCIAL ANALYST AGENT ONLINE")
    print("Supports: English, Arabic, Franco-Arabic, and General Knowledge.")
    print("Type 'exit' to quit.")
    print("="*50)

    while True:
        user_query = input("\nAsk anything: ")
        
        if user_query.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
        
        context = last_extracted_text[:12000] if last_extracted_text else "No document data."
        
        prompt = f"""
        SYSTEM: You are a professional multilingual financial assistant. 
        - If the question is about the document, use the DATA below.
        - If the question is general, use your internal knowledge.
        - Respond in the language used by the user (Arabic, Franco, or English).
        - Franco example: '7' for Ha, '3' for 'Ain.
        
        DATA: {context}
        USER QUESTION: {user_query}
        """
        
        print("\nAnalyst is typing...\n")
        stream = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}], stream=True)

        for chunk in stream:
            print(chunk['message']['content'], end='', flush=True)
        print("\n")