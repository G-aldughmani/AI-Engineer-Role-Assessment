# AI Engineer Role Assessment - Documentation

**Candidate:** Ghada 
**Date:** June 8, 2026

## Projects Overview

| Project | Status | Key Files |
|---------|--------|-----------|
| Project 1: Real Estate Agent | ✅ Complete | `/project1-real-estate-agent/` |
| Project 2: Quotation Generator | ✅ Complete | `/project2-quotation-agent/` |

## Common Technical Decisions

| Decision | Choice | Reason |
|----------|--------|--------|
| Language | Python 3.8+ | Ecosystem, simplicity |
| AI Model | OpenRouter (GPT-3.5-turbo) | Provided API key |
| Data Storage | JSON files | No DB setup required |
| API Keys | `.env` + python-dotenv | Security |

## AI Usage Strategy (Both Projects)
- AI used ONLY for **extraction** (NLU)
- Calculations & matching done **programmatically**
- Prevents hallucinations

## Shared Assumptions
- All prices in SAR
- Synthetic data labeled
- No persistent database

## Limitations (Cross-Project)
- API dependency
- Small dataset scale
- No fuzzy matching

## Project 2 Specific Assumptions
- VAT at 15% (Saudi standard)
- Timeline estimated in business days
- Payment terms: 50% upfront, 50% on completion
- Quotation valid for 30 days