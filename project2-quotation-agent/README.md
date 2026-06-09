# AI Quotation Generator Agent

## Overview

An AI-powered agent that generates professional quotations from natural language project requests. The agent extracts services, quantities, and client details using OpenRouter AI, matches them against a pricing catalog, calculates VAT (15%), and produces a structured quotation with scope of work, timeline, payment terms, and optional add-ons.

---

## Features

* Natural language understanding via OpenRouter (GPT-3.5 Turbo)
* Extracts:

  * Services
  * Quantities
  * Client name
* Pricing catalog with 15+ services:

  * Web Design
  * SEO
  * Hosting
  * E-commerce
  * AI Chatbot Integration
  * And more
* Line-item calculation with 15% VAT
* Generates quotation number, date, and validity period
* Includes:

  * Project summary
  * Scope of work
  * Timeline estimate
  * Payment terms
* Suggests relevant add-ons based on requested services
* Professional quotation formatting
* No hardcoded API keys (uses `.env`)

---

## Installation

### Prerequisites

* Python 3.8+
* OpenRouter API Key

### Setup

```bash
cd project2-quotation-agent

pip install -r requirements.txt

cp .env.example .env

# Edit .env and add your OpenRouter API key
```

---

## Usage

### Run the Agent

```bash
python src/agent.py
```

---

## Example Interaction

### User Input

```text
Create a quotation for a company website with 6 pages, contact form, basic SEO, hosting for one year, and monthly maintenance.
```

### Agent Output (Condensed)

```text
======================================================================
                     PROFESSIONAL QUOTATION
======================================================================

Quotation Number: Q-20260609-3821
Date Issued: 09 Jun 2026
Valid Until: 09 Jul 2026

PROJECT SUMMARY
----------------------------------------------------------------------

Based on your request, we propose:

- Website Design - 5 Pages
- Additional Website Page
- Basic SEO (Monthly)
- Hosting (Shared, Yearly)
- Monthly Maintenance

Estimated timeline: 11 business days.

SCOPE OF WORK
----------------------------------------------------------------------

1. Website Design - 5 Pages × 1 project
   Unit Price: 2,500.00 SAR
   Line Total: 2,500.00 SAR

...

TOTALS
----------------------------------------------------------------------

Subtotal:      5,380.00 SAR
VAT (15%):       807.00 SAR
GRAND TOTAL:   6,187.00 SAR

TIMELINE ESTIMATE
----------------------------------------------------------------------

11 business days

PAYMENT TERMS
----------------------------------------------------------------------

50% upfront, 50% upon completion.

RECOMMENDED ADD-ONS
----------------------------------------------------------------------

• Annual Hosting Package
• Basic SEO Monthly Plan

======================================================================
Thank you for choosing our services.
======================================================================
```

### Exit

Type any of the following:

```text
quit
exit
q
```

---

## Project Structure

```text
project2-quotation-agent/
│
├── data/
│   └── pricing_catalog.json
│
├── src/
│   ├── agent.py
│   ├── quotation_generator.py
│   └── utils.py
│
├── tests/
│   └── sample_quotations.md
│
├── requirements.txt
├── .env.example
├── README.md
└── WORK_LOG.md
```

---

## Pricing Assumptions

* All prices are in Saudi Riyals (SAR).
* VAT is fixed at 15%.
* Unit prices are based on market averages for small to medium projects.
* Additional pages beyond the 5-page package cost **300 SAR per page**.
* Hosting refers to annual shared hosting.
* Domain registration is billed separately.
* Maintenance includes:

  * 2 hours of changes per month
  * Additional hours billed at **200 SAR/hour**
* Timelines are estimated in business days and may vary based on client feedback.

---

## AI Usage Strategy

The AI model is used only for:

* Service extraction
* Quantity extraction
* Client name extraction

All business logic is handled programmatically:

* Service matching
* Pricing calculations
* VAT calculations
* Timeline estimation
* Quotation formatting

This approach minimizes hallucinations and ensures accurate financial calculations.

---

## Limitations

* No fuzzy matching for service names
* Small service catalog (15 services)
* No session memory
* Rule-based timeline estimation
* No discount support
* Single-currency support (SAR only)
* Timeline extraction from user input is not implemented; timeline is calculated based on selected services instead. Special requirements extraction is also not supported.

---

## Future Improvements

* Fuzzy string matching (e.g., FuzzyWuzzy)
* Database storage for quotations and client history
* PDF export functionality
* Discount engine
* Multiple tax-rate support
* Enhanced Arabic language support
* Streamlit web interface

---

## Testing

Test inputs and sample outputs are available in:

```text
tests/sample_quotations.md
```

### Validated Test Cases

1. Company website with:

   * 6 pages
   * SEO
   * Hosting
   * Maintenance

2. E-commerce website with:

   * Logo design
   * AI chatbot integration

3. Brochure website with:

   * Hosting
   * Domain registration

All test cases generate valid quotations with correct calculations.

---

## Environment Variables

Create a `.env` file:

```env
OPENROUTER_API_KEY=sk-or-v1-your-key-here
```

---

## Dependencies

| Package       | Purpose                      |
| ------------- | ---------------------------- |
| python-dotenv | Manage environment variables |
| requests      | Call OpenRouter API          |

---

## Author

**Candidate:** AI Engineer Role Assessment

**Date:** June 9, 2026
