import json
import os

def load_properties(file_path="data/properties.json"):
    """Load properties from JSON file"""
    # Get the absolute path (works from anywhere in project)
    current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(current_dir, file_path)
    
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('properties', [])
    except FileNotFoundError:
        print(f"Error: Could not find {full_path}")
        return []
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {full_path}")
        return []

def format_property(prop):
    """Format property for display"""
    beds_str = f"{prop['bedrooms']} bed" if prop['bedrooms'] > 0 else "Studio"
    beds_str += "s" if prop['bedrooms'] > 1 else ""
    
    return f"""
🏠 {prop['title']}
   📍 {prop['city']} - {prop['district']}
   💰 {prop['price']:,} SAR ({prop['purpose']})
   🛏️ {beds_str} | 🛁 {prop['bathrooms']} bath | 📐 {prop['area']}m²
   🚗 Parking: {'✅' if prop['parking'] else '❌'} | 🛋️ Furnishing: {prop['furnishing']}
   📝 {prop['description']}
"""