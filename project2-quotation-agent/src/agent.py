import os
import json
import re
from dotenv import load_dotenv
import requests
from utils import load_pricing_catalog
from quotation_generator import match_services, calculate_totals, generate_timeline, generate_addon_recommendations, generate_quotation

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def extract_request_details(user_input):
    """Use AI to extract services, quantities, and client name from natural language"""
    if not OPENROUTER_API_KEY:
        return {"error": "API key missing"}
    
    prompt = f"""
    Extract project information from the following user request. Return ONLY valid JSON, no other text.
    
    User: "{user_input}"
    
    Output format:
    {{
        "client_name": "name if mentioned, else null",
        "items": [
            {{"name": "service description", "quantity": number}},
            ...
        ]
    }}
    
    Rules:
    - Extract each requested service or product.
    - If quantity is not specified, use 1.
    - Client name: if the user says "for X" or "client X", capture it.
    - Be flexible: e.g., "6 pages" -> quantity 6 of "website page".
    """
    
    try:
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            timeout=30,
            data=json.dumps({
                "model": "openai/gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1,
            })
        )
        if response.status_code == 200:
            result = response.json()
            ai_response = result['choices'][0]['message']['content']
            ai_response = re.sub(r'```json|```', '', ai_response).strip()
            data = json.loads(ai_response)
            # Ensure items exist
            if 'items' not in data:
                data['items'] = []
            for item in data['items']:
                if 'quantity' not in item or item['quantity'] is None:
                    item['quantity'] = 1
            return data
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}

def main():
    print("\n" + "="*70)
    print("📄 AI Quotation Generator Agent")
    print("="*70)
    print("\nDescribe your project in natural language.")
    print("Example: 'Create a quotation for a company website with 6 pages, contact form, basic SEO, hosting for one year, and monthly maintenance.'")
    print("Type 'quit' to exit.\n")
    
    catalog = load_pricing_catalog()
    if not catalog:
        print("Error: Could not load pricing catalog. Make sure data/pricing_catalog.json exists.")
        return
    print(f"✅ Loaded {len(catalog)} services from catalog.\n")
    
    while True:
        user_input = input("🔍 Your request: ").strip()
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using Quotation Agent. Goodbye! 👋")
            break
        if not user_input:
            continue
        
        print("\n📝 Analyzing your request...")
        extracted = extract_request_details(user_input)
        if "error" in extracted:
            print(f"❌ Extraction failed: {extracted['error']}")
            continue
        
        client_name = extracted.get('client_name')
        items = extracted.get('items', [])
        
        if not items:
            print("⚠️ No services could be extracted. Please rephrase your request.")
            continue
        
        print("\n🔧 Extracted services and quantities:")
        for it in items:
            print(f"   - {it['name']} (quantity: {it['quantity']})")
        
            # Match with catalog
        matches = match_services(catalog, items)
        
        # Check for unmatched services (but do NOT stop, just show warning)
        unmatched = [m for m in matches if m[0] is None]
        if unmatched:
            print("\n⚠️ Warning: The following services were not found in our catalog:")
            for _, name, qty, reason in unmatched:
                print(f"   • {name} (x{qty}) -> {reason}")
            print("\nWe will generate a quotation for the matched services only.\n")
        
        # Calculate totals (only matched services contribute)
        totals = calculate_totals(matches)
        timeline = generate_timeline("", matches)
        addons = generate_addon_recommendations(catalog, matches)
        
        # Generate full quotation
        quotation = generate_quotation(user_input, client_name, matches, totals, timeline, addons)
        
        print("\n" + quotation)
        print("\n✅ Quotation generated. You can copy it or save as a text file.\n")

if __name__ == "__main__":
    main()