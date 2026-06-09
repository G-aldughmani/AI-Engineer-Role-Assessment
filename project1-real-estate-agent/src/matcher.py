def match_properties(properties, criteria):
    """
    Match properties based on criteria
    Returns list of (property, score, reasons)
    """
    matches = []
    
    for prop in properties:
        score = 0
        reasons = []
        
        # ----- REQUIRED FILTERS (Skip if not match) -----
        
        # 1. City match (required if specified)
        if criteria.get('city') and criteria['city'].lower() != prop['city'].lower():
            continue
        
        # 2. Purpose match (required if specified)
        if criteria.get('purpose'):
            if criteria['purpose'].lower() != prop['purpose'].lower():
                continue
        
        # 3. Property type match (required if specified)
        if criteria.get('property_type'):
            if criteria['property_type'].lower() != prop['type'].lower():
                continue
        
        # 4. Bedrooms minimum (required if specified)
        req_beds = criteria.get('bedrooms')
        if req_beds is not None and req_beds > 0:
            if prop['bedrooms'] < req_beds:
                continue
        
        # ----- SCORING (Points for good matches) -----
        
        # 1. Budget match (no hard rejection, just points)
        max_price = criteria.get('max_price')
        if max_price is not None:
            if prop['price'] <= max_price:
                score += 35
                reasons.append(f"✅ Within budget ({prop['price']:,} ≤ {max_price:,})")
            else:
                over_by = prop['price'] - max_price
                score -= 20
                reasons.append(f"⚠️ Over budget by {over_by:,} SAR")
        
        # 2. Bedrooms exact match
        if req_beds is not None:
            if prop['bedrooms'] == req_beds:
                score += 30
                reasons.append(f"✅ Exactly {req_beds} bedrooms")
            elif prop['bedrooms'] > req_beds:
                score += 15
                reasons.append(f"✅ {prop['bedrooms']} bedrooms (more than {req_beds})")
        
        # 3. Furnishing match
        req_furn = criteria.get('furnishing')
        if req_furn:
            actual_furn = prop['furnishing'].lower()
            if req_furn.lower() == actual_furn:
                score += 20
                reasons.append(f"✅ {req_furn} as requested")
            elif req_furn.lower() == 'furnished' and actual_furn == 'semi-furnished':
                score += 10
                reasons.append(f"🟡 Semi-furnished (close to furnished)")
        
        # 4. Parking match
        if criteria.get('parking') is True:
            if prop['parking']:
                score += 15
                reasons.append(f"✅ Parking available")
            else:
                score -= 10
                reasons.append(f"❌ No parking")
        
        # 5. Purpose bonus
        if criteria.get('purpose') and criteria['purpose'].lower() == prop['purpose'].lower():
            score += 15
        
        # نضيف العقار دائماً (حتى لو score سلبي)
        matches.append((prop, score, reasons))
    
    # ترتيب تنازلي حسب النقاط
    matches.sort(key=lambda x: x[1], reverse=True)
    
    # نرجع أكبر 5
    return matches[:5]

def get_top_recommendations(properties, criteria, top_n=5):
    """Get top N recommendations with reasons"""
    matches = match_properties(properties, criteria)
    return matches[:top_n]