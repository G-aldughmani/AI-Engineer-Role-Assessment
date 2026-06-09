import os
import json
from dotenv import load_dotenv
import requests
from utils import load_properties, format_property
from matcher import get_top_recommendations

# Load environment variables
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def extract_requirements_with_ai(user_input):
    """Use AI to extract requirements from natural language"""
    
    if not OPENROUTER_API_KEY:
        return {"error": "API key not found. Please set OPENROUTER_API_KEY in .env file"}
    
    prompt = f"""
    Extract property search requirements from this user request.
    Return ONLY valid JSON, no other text.
    
    User request: "{user_input}"
    
    Output format:
    {{
        "city": "city name or null",
        "district": "district or null", 
        "property_type": "apartment|villa|studio|townhouse|house or null",
        "purpose": "rent|sale or null",
        "max_price": number or null,
        "bedrooms": number or null,
        "bathrooms": number or null,
        "area_min": number or null,
        "parking": true or null,
        "furnishing": "furnished|semi-furnished|unfurnished or null"
    }}
    
    Rules:
    - If information is missing, use null (NOT empty string)
    - For prices, extract only the number
    - parking: true only if explicitly mentioned
    - bedrooms: convert 'two' to 2, etc.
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
            # Clean response
            ai_response = ai_response.replace('```json', '').replace('```', '').strip()
            criteria = json.loads(ai_response)
            # Convert null to None
            for key in criteria:
                if criteria[key] == 'null' or criteria[key] == 'None':
                    criteria[key] = None
            return criteria
        else:
            return {"error": f"API Error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Request failed: {str(e)}"}

def ask_follow_up(missing_fields):
    """Generate follow-up questions for missing requirements"""
    questions = []
    if 'city' in missing_fields:
        questions.append("Which city are you interested in? (Riyadh, Jeddah, Dammam, Khobar)")
    if 'max_price' in missing_fields:
        questions.append("What is your maximum budget?")
    if 'bedrooms' in missing_fields:
        questions.append("How many bedrooms do you need?")
    if 'purpose' in missing_fields:
        questions.append("Are you looking to rent or buy?")
    
    return " ".join(questions) if questions else "Please provide more details about your requirements."

def main():
    print("\n" + "="*60)
    print("🏠 AI Real Estate Property Recommendation Agent")
    print("="*60)
    print("\nType 'quit' to exit\n")
    
    # Load properties
    properties = load_properties()
    if not properties:
        print("Error: No properties found. Please check data/properties.json")
        return
    
    print(f"✅ Loaded {len(properties)} properties in database\n")
    
    while True:
        user_input = input("\n🔍 What are you looking for? > ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using Real Estate Agent! Goodbye 👋")
            break
        
        if not user_input:
            print("Please enter your requirements.")
            continue
        
        print("\n📝 Analyzing your request...\n")
        
        # Extract requirements using AI
        criteria = extract_requirements_with_ai(user_input)
        
        if "error" in criteria:
            print(f"❌ {criteria['error']}")
            print("Using fallback basic extraction...")
            # Simple fallback: just search by keyword
            criteria = {"city": None, "max_price": None, "bedrooms": None, "purpose": None}
        
        # MANUAL FIX: If property_type is 'studio', set bedrooms = 0
        if criteria.get('property_type') == 'studio':
            criteria['bedrooms'] = 0
            print("   (Auto-detected: studio = 0 bedrooms)")
        
        # Check for missing critical fields (with conditional budget for sale)
        purpose = criteria.get('purpose')
        
        # For studio, bedrooms is not required (already set to 0)
        if criteria.get('property_type') == 'studio':
            critical_fields = ['city', 'max_price', 'purpose']
        elif purpose == 'sale':
            critical_fields = ['city', 'bedrooms', 'purpose']
        else:
            critical_fields = ['city', 'max_price', 'bedrooms', 'purpose']
        
        missing = [f for f in critical_fields if not criteria.get(f)]
        if missing:
            print("⚠️ Your request is missing some important details.")
            follow_up = ask_follow_up(missing)
            print(f"❓ {follow_up}")
            continue
        
        print("🔧 Extracted Criteria:")
        print("-" * 40)
        for key, value in criteria.items():
            if value:
                print(f"   {key}: {value}")
        
        # Get recommendations
        recommendations = get_top_recommendations(properties, criteria)
        
        if not recommendations:
            print("\n❌ No matching properties found. Try adjusting your criteria.")
            continue
        
        print(f"\n🏆 Top {len(recommendations)} Recommendations:")
        print("="*60)
        
        for idx, (prop, score, reasons) in enumerate(recommendations, 1):
            print(f"\n{idx}. {prop['title']} (Match Score: {score}%)")
            print(format_property(prop))
            print("   📋 Why this property?")
            for reason in reasons[:3]:  # Show top 3 reasons
                print(f"      {reason}")
        
        print("\n" + "="*60)

if __name__ == "__main__":
    main()