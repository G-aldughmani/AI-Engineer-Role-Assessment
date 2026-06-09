# Project 1: Real Estate Agent - Work Log

## Task Completion Checklist

* [x] Create `properties.json` with 30 property listings
* [x] Implement `utils.py` for data loading and formatting
* [x] Implement `matcher.py` for property matching and scoring
* [x] Implement `agent.py` for AI integration and query handling
* [x] Test 5 sample user queries
* [x] Write `README.md`
* [x] Upload project to GitHub

---

## Problems Solved

### Problem 1: API Returns `"null"` as a String

**Issue**

The AI occasionally returned `"null"` as a string value instead of a Python `None` value.

**Solution**

Added null-value conversion logic in `agent.py`.

---

### Problem 2: Bedrooms Comparison Error (`NoneType` vs `int`)

**Issue**

The matcher attempted to compare bedroom values when the requested number of bedrooms was missing.

**Solution**

Added validation before performing bedroom comparisons.

```python
if req_beds is not None:
    ...
```

---

### Problem 3: OpenRouter Package Not Found

**Issue**

The `openrouter` package was unavailable in the execution environment.

**Solution**

Removed the dependency and used the `requests` library directly for API communication.

---

## Test Results

| Test Case | Query | Result |
| --------- | ----- | ------ |
| 1 | 2-bedroom furnished apartment in Riyadh under 7,000 SAR | 4 matches |
| 2 | Studio apartment in Jeddah under 3,000 SAR | 1 match |
| 3 | 5-bedroom villa in Riyadh under 15,000 SAR | 3 matches |
| 4 | 2-bedroom apartment for sale in Dammam | 1 match |
| 5 | 4‑bed townhouse with parking under 8k in Jeddah | 1 match |

---

## Design Decisions

### 1. Scoring Weights

| Criterion     | Weight |
| ------------- | ------ |
| Budget        | 35     |
| Bedrooms      | 30     |
| Property Type | 20     |
| Furnishing    | 20     |
| Parking       | 15     |
| Purpose       | 15     |

### 2. Follow-Up Questions

The agent requests additional information only when the following critical fields are missing:

* City
* Budget
* Bedrooms
* Purpose

### 3. Data Storage

A JSON file was selected instead of a database because:

* Only 30 records are required
* Simpler project setup
* No database configuration needed
* Suitable for assessment requirements

---

## Files Created

```text
data/properties.json
src/agent.py
src/matcher.py
src/utils.py
tests/test_inputs.txt
tests/sample_outputs.md
requirements.txt
.env.example
README.md
WORK_LOG.md
```

---

## Final Fixes (June 8, 2026)

### Issue 1: Studio Requests Returned Null Bedrooms

#### Problem

Studio requests sometimes returned:

```python
bedrooms = None
```

which caused matching issues.

#### Solution

Automatically convert studio properties to zero bedrooms.

```python
if criteria.get("property_type") == "studio":
    criteria["bedrooms"] = 0
```

#### Status

✅ Fixed

---

### Issue 2: Sale Properties Incorrectly Required a Budget

#### Problem

The agent requested a budget even when the property purpose was `sale`.

#### Solution

Use different validation rules depending on the property purpose.

```python
if purpose == "sale":
    critical_fields = ["city", "bedrooms", "purpose"]
else:
    critical_fields = ["city", "max_price", "bedrooms", "purpose"]
```

#### Status

✅ Fixed

---

### Issue 3: Studio Requests Failed Critical Field Validation

#### Problem

Studio requests were still being validated as if a bedroom count were required.

#### Solution

Add a special validation rule for studios.

```python
if criteria.get("property_type") == "studio":
    critical_fields = ["city", "max_price", "purpose"]
```

#### Status

✅ Fixed

---

## Project Status

### Completed Components

* Property dataset creation
* Property matching algorithm
* AI-powered criteria extraction
* Recommendation engine
* Test case validation
* Documentation
* GitHub repository preparation

### Outstanding Improvements

* Fuzzy location matching
* Response caching
* Additional property listings
* Streamlit web interface
* Real estate API integration

---

## Final Outcome

The project successfully meets all assessment requirements:

* AI-powered natural language understanding
* Property recommendation system
* Explainable ranking and scoring
* Synthetic dataset with 30 listings
* Documentation and testing included
* Environment variable support for API keys

**Overall Status:** ✅ Completed
