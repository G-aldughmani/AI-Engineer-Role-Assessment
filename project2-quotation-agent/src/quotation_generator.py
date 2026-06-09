import re
from datetime import datetime, timedelta
from utils import generate_quotation_number, format_currency

# Keywords mapping for each service
SERVICE_KEYWORDS = {
    "Website Design - 5 Pages": ["website", "site", "web design", "company website", "brochure website"],
    "Additional Website Page": ["additional page", "extra page", "page", "pages"],
    "E-commerce Setup": ["ecommerce", "e-commerce", "online store", "product catalog", "shop"],
    "Payment Gateway Integration": ["payment gateway", "payment", "gateway"],
    "Basic SEO (Monthly)": ["seo", "search engine", "basic seo"],
    "Hosting (Shared, Yearly)": ["hosting", "shared hosting", "web host"],
    "Domain Registration (.com)": ["domain", ".com", "domain name"],
    "Logo Design": ["logo", "brand", "logo design"],
    "Monthly Maintenance": ["maintenance", "monthly maintenance", "support"],
    "AI Chatbot Integration": ["chatbot", "ai chatbot", "bot"],
    "Content Writing (per 500 words)": ["content writing", "content", "copywriting"],
    "UI/UX Design (per screen)": ["ui/ux", "ui design", "ux design", "screen design"],
    "Social Media Management (Monthly)": ["social media", "smm", "social management"],
    "Consulting Hour": ["consulting", "consultation", "advice"],
    "Website Migration": ["migration", "transfer website", "move site"],
    "Contact Form Integration": ["contact form", "contact us", "form"]
}

def extract_pages_and_split(req_name, req_quantity):
    """
    If the request contains a number of pages (e.g., '6 pages'), return:
    - base_website_needed: True/False
    - extra_pages: number of extra pages beyond 5
    """
    match = re.search(r'(\d+)\s*page', req_name, re.IGNORECASE)
    if match:
        total_pages = int(match.group(1))
        if total_pages > 5:
            return True, total_pages - 5
        else:
            return True, 0
    return False, 0

def match_services(services, requested_items):
    """
    Enhanced matching that handles:
    - Splitting 'X pages' into base website + extra pages
    - Allowing partial matches but still proceeding
    """
    final_matches = []
    
    for req in requested_items:
        req_name = req['name'].lower()
        req_quantity = req.get('quantity', 1)
        
        # Check if this request is about a website with many pages
        needs_base, extra_pages = extract_pages_and_split(req_name, req_quantity)
        
        matched_any = False
        
        # First, try to match each requested item normally
        best_match = None
        best_score = 0
        best_reason = ""
        
        for service in services:
            service_name = service['name']
            keywords = SERVICE_KEYWORDS.get(service_name, [service_name.lower()])
            score = 0
            for kw in keywords:
                if kw in req_name:
                    score = 100
                    best_reason = f"Matched keyword '{kw}' to {service_name}"
                    break
                elif req_name in kw:
                    score = 50
                    best_reason = f"Partial match '{req_name}' to {service_name}"
                    break
            if score > best_score:
                best_score = score
                best_match = service
                best_reason = best_reason
        
        if best_match and best_score > 0:
            # Special handling for website pages
            if best_match['name'] == "Website Design - 5 Pages" and extra_pages > 0:
                final_matches.append((best_match, 1, best_match['base_price'], best_reason))
                # Add extra pages as separate line item
                extra_service = next((s for s in services if s['name'] == "Additional Website Page"), None)
                if extra_service:
                    extra_total = extra_service['base_price'] * extra_pages
                    final_matches.append((extra_service, extra_pages, extra_total, f"Auto-added for {extra_pages} extra pages"))
                matched_any = True
            else:
                final_matches.append((best_match, req_quantity, best_match['base_price'] * req_quantity, best_reason))
                matched_any = True
        else:
            # No match found - we'll still add as unmatched but allow continuation
            final_matches.append((None, req_name, req_quantity, f"No matching service found for '{req_name}'"))
    
    return final_matches

def calculate_totals(matches):
    """Calculate subtotal, VAT (15%), grand total"""
    subtotal = sum(item[2] for item in matches if item[0] is not None)
    vat = subtotal * 0.15
    total = subtotal + vat
    return {
        'subtotal': subtotal,
        'vat': vat,
        'total': total
    }

def generate_timeline(project_type, items):
    days = 0
    for item in items:
        if item[0] is None:
            continue
        service = item[0]
        if service['category'] == 'web-design':
            days += 5
        elif service['category'] == 'e-commerce':
            days += 10
        elif service['category'] == 'ai':
            days += 7
        elif 'design' in service['category']:
            days += 3
        else:
            days += 1
    days = max(days, 3)
    start_date = datetime.now().date()
    end_date = start_date + timedelta(days=days)
    return f"{days} business days (from {start_date.strftime('%d %b %Y')} to {end_date.strftime('%d %b %Y')})"

def generate_payment_terms():
    return "50% upfront, 50% upon completion. Payment via bank transfer or credit card."

def generate_terms_conditions():
    return """- All prices are in Saudi Riyals (SAR) and include 15% VAT where applicable.
- This quotation is valid for 30 days from the date of issue.
- Any additional work not listed will be charged separately.
- The client must provide all necessary content and feedback within agreed timeframes.
- Ownership of deliverables transfers after full payment."""

def generate_addon_recommendations(services, matches):
    addons = []
    matched_names = [item[0]['name'].lower() for item in matches if item[0]]
    if any('website' in name for name in matched_names):
        if not any('hosting' in name for name in matched_names):
            addons.append("Annual hosting package (480 SAR/year)")
        if not any('seo' in name for name in matched_names):
            addons.append("Basic SEO monthly plan (1,200 SAR/month)")
    if any('logo' in name for name in matched_names):
        addons.append("Brand identity package (3,000 SAR) - includes logo, business card, and letterhead")
    if any('e-commerce' in name for name in matched_names):
        addons.append("Payment gateway integration (1,500 SAR)")
        addons.append("Monthly maintenance for e-commerce (1,200 SAR/month)")
    return addons[:3]

def generate_project_summary(user_request, matches, timeline):
    services_list = [item[0]['name'] for item in matches if item[0]]
    if not services_list:
        return "No services were successfully matched."
    return f"Based on your request: \"{user_request}\", we propose the following services: {', '.join(services_list)}. Estimated timeline: {timeline}"

def generate_quotation(user_request, client_name, matches, totals, timeline, addons):
    q_number = generate_quotation_number()
    date_issued = datetime.now().strftime("%d %b %Y")
    valid_until = (datetime.now() + timedelta(days=30)).strftime("%d %b %Y")
    
    lines = []
    lines.append("=" * 70)
    lines.append("                     PROFESSIONAL QUOTATION")
    lines.append("=" * 70)
    lines.append(f"Quotation Number: {q_number}")
    lines.append(f"Date Issued: {date_issued}")
    lines.append(f"Valid Until: {valid_until}")
    if client_name:
        lines.append(f"Client: {client_name}")
    lines.append("")
    lines.append("PROJECT SUMMARY")
    lines.append("-" * 70)
    lines.append(generate_project_summary(user_request, matches, timeline))
    lines.append("")
    lines.append("SCOPE OF WORK (Line Items)")
    lines.append("-" * 70)
    
    for idx, (service, quantity, line_total, reason) in enumerate(matches, 1):
        if service:
            lines.append(f"{idx}. {service['name']} × {quantity} {service['unit']}")
            lines.append(f"   Unit Price: {format_currency(service['base_price'])}")
            lines.append(f"   Line Total: {format_currency(line_total)}")
            lines.append(f"   Note: {reason}")
        else:
            lines.append(f"{idx}. {reason} (Requested: {quantity}) - This service is not in our catalog.")
        lines.append("")
    
    lines.append("TOTALS")
    lines.append("-" * 70)
    lines.append(f"Subtotal: {format_currency(totals['subtotal'])}")
    lines.append(f"VAT (15%): {format_currency(totals['vat'])}")
    lines.append(f"GRAND TOTAL: {format_currency(totals['total'])}")
    lines.append("")
    
    lines.append("TIMELINE ESTIMATE")
    lines.append("-" * 70)
    lines.append(timeline)
    lines.append("")
    
    lines.append("PAYMENT TERMS")
    lines.append("-" * 70)
    lines.append(generate_payment_terms())
    lines.append("")
    
    if addons:
        lines.append("RECOMMENDED ADD-ONS (Optional)")
        lines.append("-" * 70)
        for addon in addons:
            lines.append(f"• {addon}")
        lines.append("")
    
    lines.append("TERMS AND CONDITIONS")
    lines.append("-" * 70)
    lines.append(generate_terms_conditions())
    lines.append("")
    lines.append("=" * 70)
    lines.append("Thank you for choosing our services. To accept, please sign and return this quotation.")
    lines.append("For inquiries, contact: quotes@example.com")
    
    return "\n".join(lines)