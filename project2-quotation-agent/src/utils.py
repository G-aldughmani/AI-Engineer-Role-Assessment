import json
import os
from datetime import datetime

def load_pricing_catalog(file_path="data/pricing_catalog.json"):
    """Load pricing catalog from JSON file"""
    current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_path = os.path.join(current_dir, file_path)
    
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('services', [])
    except FileNotFoundError:
        print(f"Error: Could not find {full_path}")
        return []
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {full_path}")
        return []

def generate_quotation_number():
    """Generate unique quotation number: Q-YYYYMMDD-XXXX"""
    date_str = datetime.now().strftime("%Y%m%d")
    # For simplicity, use timestamp last 4 digits
    import random
    random.seed(datetime.now().timestamp())
    suffix = random.randint(1000, 9999)
    return f"Q-{date_str}-{suffix}"

def format_currency(amount):
    """Format number as SAR currency"""
    return f"{amount:,.2f} SAR"