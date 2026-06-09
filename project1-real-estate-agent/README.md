# AI Real Estate Property Recommendation Agent

## Overview

An AI-powered agent that understands natural language property requests and recommends suitable real estate listings from a database of 30 properties.

The agent extracts user requirements, searches available property data, and returns the best matching properties with clear explanations.

---

## Features

- Natural language understanding using OpenRouter AI (GPT-3.5-turbo)
- Extracts:
  - City
  - Budget
  - Bedrooms
  - Furnishing
  - Parking
  - Property Type
  - Purpose (Rent / Sale)
- Intelligent matching with a scoring system (0–100+ points)
- Returns the top 3–5 recommendations with explanations
- Handles missing requirements through follow-up questions
- No hardcoded API keys (uses `.env`)

---

## Installation

### Prerequisites

- Python 3.8+
- OpenRouter API Key (provided in the assessment)

### Setup

```bash
cd project1-real-estate-agent

pip install -r requirements.txt

cp .env.example .env
```

Edit `.env` and add your API key.

---

## Usage

### Run the Agent

```bash
python src/agent.py
```

### Example Interaction

#### User Input

```text
I need a furnished 2-bedroom apartment in Riyadh with parking, budget under 7,000 SAR/month
```

#### Agent Output

```text
🔧 Extracted Criteria:
   city: Riyadh
   property_type: apartment
   purpose: rent
   max_price: 7000
   bedrooms: 2
   parking: True
   furnishing: furnished

🏆 Top 4 Recommendations:

1. Affordable 2-Bedroom (Match Score: 80%)

   📍 Riyadh - Al Manakh
   💰 3,800 SAR (rent)
   🛏️ 2 beds | 🛁 1 bath | 📐 85m²
   🚗 Parking: ✅ | 🛋️ Furnishing: unfurnished

   📋 Why this property?
      ✅ Within budget
      ✅ Exactly 2 bedrooms
      ✅ Parking available

2. Executive Apartment (Match Score: 45%)

   📍 Riyadh - Al Muruj
   💰 7,500 SAR (rent)
   🛏️ 2 beds | 🛁 2 bath | 📐 120m²
   🚗 Parking: ✅ | 🛋️ Furnishing: furnished

   📋 Why this property?
      ⚠️ Over budget by 500 SAR
      ✅ Exactly 2 bedrooms
      ✅ Furnished as requested

3. Luxury Apartment in Olaya (Match Score: 30%)

   📍 Riyadh - Olaya
   💰 8,500 SAR (rent)
   🛏️ 3 beds | 🛁 3 bath | 📐 140m²
   🚗 Parking: ✅ | 🛋️ Furnishing: furnished

   📋 Why this property?
      ⚠️ Over budget by 1,500 SAR
      ✅ 3 bedrooms (more than 2)
      ✅ Furnished as requested

4. Penthouse in Kingdom Tower (Match Score: 30%)

   📍 Riyadh - Al Olaya
   💰 25,000 SAR (rent)
   🛏️ 4 beds | 🛁 4 bath | 📐 280m²
   🚗 Parking: ✅ | 🛋️ Furnishing: furnished

   📋 Why this property?
      ⚠️ Over budget by 18,000 SAR
      ✅ 4 bedrooms (more than 2)
      ✅ Furnished as requested
```

### Exit

Type any of the following commands to stop the agent:

```text
quit
exit
q
```

---

## Project Structure

```text
project1-real-estate-agent/
├── data/
│   └── properties.json          # 30 synthetic property listings
│
├── src/
│   ├── agent.py                 # Main AI agent (OpenRouter integration)
│   ├── matcher.py               # Property matching & scoring algorithm
│   └── utils.py                 # Data loading & formatting utilities
│
├── tests/
│   ├── test_inputs.txt          # Test input examples
│   └── sample_outputs.md        # Sample outputs with analysis
│
├── requirements.txt
├── .env.example
├── README.md
└── WORK_LOG.md
```

---

## Matching Logic

### Scoring Algorithm

| Criteria | Points | Condition |
|-----------|---------|------------|
| Budget | +35 | Within budget |
| Budget | -20 | Over budget |
| Bedrooms | +30 | Exact match |
| Bedrooms | +15 | Meets minimum requirement |
| Property Type | +20 | Exact match |
| Furnishing | +20 | Exact match |
| Furnishing | +10 | Semi-furnished vs furnished |
| Parking | +15 | Available when requested |
| Parking | -10 | Not available when requested |
| Purpose | +15 | Rent/Sale match |

---

### Matching Process

#### 1. Filter

Exclude properties that do not match:

- City
- Purpose
- Property Type
- Minimum bedrooms

#### 2. Score

Calculate a score for every remaining property.

#### 3. Rank

Sort properties by score (highest first).

#### 4. Select

Return the top 5 recommendations with explanations.

---

## Example Score Calculation

### Request

```text
2-bedroom apartment
Budget: 7,000 SAR
Furnished
Parking required
```

### Property A

```text
2-bedroom
3,800 SAR
Unfurnished
Parking available
```

| Criteria | Points | Reason |
|-----------|---------|---------|
| Bedrooms | +30 | Exact match |
| Budget | +35 | Within budget |
| Parking | +15 | Available |
| Furnishing | 0 | No match |
| **Total** | **80** | |

### Property B

```text
2-bedroom
7,500 SAR
Furnished
Parking available
```

| Criteria | Points | Reason |
|-----------|---------|---------|
| Bedrooms | +30 | Exact match |
| Budget | -20 | Over budget by 500 SAR |
| Parking | +15 | Available |
| Furnishing | +20 | Exact match |
| **Total** | **45** | |

---

## Assumptions

- All prices are in Saudi Riyals (SAR).
- Budget comparison: The agent treats “under X” and “up to X” as price ≤ X for simplicity. In a future version, we could distinguish strict inequalities.
- Studio properties are automatically treated as 0 bedrooms.
- Rental properties use monthly pricing.
- Sale properties use total purchase pricing.
- If no city is specified, all cities are searched.
- All properties are synthetic and clearly labeled in `properties.json`.
- The agent asks follow-up questions for missing critical fields:
  - City
  - Budget
  - Bedrooms
  - Purpose
- Budget is not required for sale properties.
- Parking is represented as a boolean value (`True` / `False`).
- Furnishing levels:
  - Furnished
  - Semi-Furnished
  - Unfurnished

---

## Limitations

| Limitation | Impact | Workaround |
|------------|---------|------------|
| Only 30 properties | Limited search results | Expand JSON dataset |
| No persistent database | Data lost on restart | JSON acts as database |
| No fuzzy location matching | "Olaya" vs "Al Olaya" mismatch | Use exact district names |
| API dependency | Requires internet and API key | Add fallback extraction |
| No session memory | Cannot learn from previous searches | Each search is independent |

---

## Known Issues & Workarounds

| Issue | Workaround | Status |
|---------|------------|---------|
| AI returns null bedrooms for studio properties | Convert studios to 0 bedrooms in code | ✅ Resolved |
| Sale properties incorrectly required a budget | Conditional validation based on purpose | ✅ Resolved |
| No townhouse properties under 9,000 SAR | Expand property dataset | 🔄 Future Improvement |

---

## Future Improvements

### Short-Term (1–2 Weeks)

- Fuzzy location matching using `fuzzywuzzy`
- Cache API responses
- Add more Saudi cities:
  - Makkah
  - Madinah
  - Abha
  - Tabuk
- District-level filtering

### Medium-Term (1 Month)

- Streamlit web interface
- Property image support
- Price range suggestions (±10%)
- Session-based preference saving

### Long-Term (2–3 Months)

- Personalized recommendations using machine learning
- Integration with real estate platforms (Aqar, Haraj)
- React Native mobile application
- Arabic and English multilingual support

---

## Testing

### Test Files

```text
tests/test_inputs.txt
tests/sample_outputs.md
```

### Test Results Summary

| Test | Query | Result | Status |
|------|-------|--------|--------|
| 1 | 2-bed furnished apartment in Riyadh under 7,000 | 4 matches | ✅ |
| 2 | Studio in Jeddah under 3,000 | 1 match | ✅ |
| 3 | 5-bed villa in Riyadh under 15,000 | 3 matches | ✅ |
| 4 | 2-bed apartment for sale in Dammam | 1 match | ✅ |
| 5 | 4‑bed townhouse with parking under 8k in Jeddah | 1 match | ✅ |

### Success Rate

```text
80% (4 out of 5 test cases returned relevant matches)
```

### Run Tests Manually

```bash
python src/agent.py
```

Then enter each query from:

```text
tests/test_inputs.txt
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=sk-or-v1-your-api-key
```

> Note: The assessment API key is valid for 2 days and may have usage limits.

---

## Dependencies

```txt
python-dotenv==1.0.0
requests==2.31.0
```

### Dependency Purpose

| Package | Purpose |
|----------|----------|
| python-dotenv | Environment variable management |
| requests | OpenRouter API communication |

---

## Troubleshooting

| Issue | Solution |
|---------|----------|
| ModuleNotFoundError | Run `pip install -r requirements.txt` |
| API key not found | Create `.env` and add a valid key |
| No properties loaded | Verify `data/properties.json` exists |
| API timeout | Check internet connection |
| JSON parsing error | Validate API response format |
| No matching properties | Broaden search criteria |

---

## License

This project was created for assessment purposes as part of an AI Engineer Role Evaluation.

---

## Author

**Candidate:** AI Engineer Role Assessment  
**Date:** June 8, 2026