# AI Engineer Role Assessment

**Candidate:** Ghada
**Date:** June 8, 2026

---

## Overview

This repository contains two AI agents developed as part of the AI Engineer Role Assessment.

| Project                                    | Description                                  | Status     |
| ------------------------------------------ | -------------------------------------------- | ---------- |
| [Project 1](./project1-real-estate-agent/) | AI Real Estate Property Recommendation Agent | ✅ Complete |
| [Project 2](./project2-quotation-agent/)   | AI Quotation Generator Agent                 | ✅ Complete |

---

## Repository Structure

```text
AI-Engineer-Role-Assessment/
│
├── project1-real-estate-agent/
│   ├── src/
│   ├── data/
│   ├── tests/
│   └── README.md
│
├── project2-quotation-agent/
│   ├── src/
│   ├── data/
│   ├── tests/
│   └── README.md
│
├── DOCUMENTATION.md
└── README.md
```

---

# Project 1: Real Estate Property Recommendation Agent

An AI agent that understands natural language property requests and recommends suitable real estate listings based on user requirements.

## Key Features

* 30 synthetic property listings
* Natural language understanding via OpenRouter API
* Weighted scoring system for property matching
* Top 5 recommendations with explanations
* Follow-up questions for missing criteria
* Structured recommendation output

## Tech Stack

* Python
* OpenRouter API
* JSON

## Setup

```bash
cd project1-real-estate-agent

pip install -r requirements.txt

cp .env.example .env

# Add your OpenRouter API key

python src/agent.py
```

## Test Results

✅ 5 out of 5 test queries returned relevant property recommendations.

**Success Rate:** 100%

📖 See the project README for implementation details and sample outputs.

---

# Project 2: AI Quotation Generator Agent

An AI-powered agent that generates professional quotations from natural language project requests.

## Key Features

* Natural language understanding via OpenRouter API
* Service and quantity extraction
* Pricing catalog with 15+ services
* Automatic VAT calculation (15%)
* Professional quotation generation
* Timeline estimation
* Payment terms and conditions
* Optional add-on recommendations

## Tech Stack

* Python
* OpenRouter API
* JSON

## Setup

```bash
cd project2-quotation-agent

pip install -r requirements.txt

cp .env.example .env

# Add your OpenRouter API key

python src/agent.py
```

## Test Results

✅ Multiple quotation scenarios successfully generated with correct calculations.

Validated scenarios include:

1. Company website with SEO, hosting, and maintenance
2. E-commerce website with logo design and AI chatbot
3. Brochure website with hosting and domain registration

📖 See the project README for implementation details and sample quotations.

---

## Environment Variables

Create a `.env` file inside each project folder:

```env
OPENROUTER_API_KEY=sk-or-v1-your-key-here
```

---

## Notes to Evaluator

* The provided OpenRouter API key is valid for 2 days.
* All property data used in Project 1 is synthetic and clearly labeled.
* No API keys are hardcoded in the source code.
* Environment variables are managed using `.env` files.
* Sample outputs and test cases are documented in the corresponding `tests/` directories.

---

## Deliverables

* ✅ Project 1: Real Estate Property Recommendation Agent
* ✅ Project 2: AI Quotation Generator Agent
* ✅ Documentation
* ✅ Test Cases and Sample Outputs
* ✅ Environment Configuration Examples

---

## Author

**Ghada**
AI Engineer Role Assessment
June 2026
