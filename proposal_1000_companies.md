# Proposal: Building 1000 ICP-Qualified Federer Companies in One Month

## Goal

Build a verified list of 1000 Indian companies that match DeepThought's Federer ICP: promoter-led, operationally accessible, Rs.50Cr-Rs.500Cr revenue, specialty manufacturing/service capability, technical or systems-oriented decision-maker, and visible growth signals.

## Funnel

Initial universe: 4000 companies  
↓ hard filters  
Screened pool: 2500 companies  
↓ automated website + data scoring  
First-pass probable ICP: 1300 companies  
↓ human QA and evidence correction  
Final verified list: 1000 companies

## Sourcing Methods

### 1. DSIR-recognized in-house R&D units
Why it works: DSIR recognition directly signals technical seriousness, R&D investment, and differentiated capability.  
Limitation: It misses newer companies that have not applied for recognition.

### 2. Expo exhibitor lists
Examples: CPHI India, BioAsia, Aero India, IMTEX, ELECRAMA, Automation Expo, Medical Fair India.  
Why it works: Exhibiting companies are usually growth-oriented and want new markets/customers.  
Limitation: It overrepresents companies with marketing budgets.

### 3. BSE SME and NSE Emerge
Why it works: public financials, revenue, directors, ownership, and annual reports are available.  
Limitation: misses most private MSMEs.

### 4. Regulatory and certification databases
Examples: USFDA, WHO-GMP, EU-GMP, CDSCO, AS9100, ISO 13485, ZED, NABL where relevant.  
Why it works: certification is strong evidence for manufacturer status, systems maturity, and export readiness.  
Limitation: biased toward pharma, medical devices and aerospace.

### 5. Industry association member directories
Examples: ACMA, ELCINA, IDMA, BDMA, AIPMA, Indian Machine Tool Manufacturers Association, Seed Association of India.  
Why it works: association membership gives segment-specific discovery and often includes product category/location.  
Limitation: duplicate and stale data.

### 6. MCA / Tofler / Zauba / paid company data
Why it works: helps check revenue, directors, ownership, age, address and filing activity.  
Limitation: noisy and not enough to prove differentiation.

### 7. LinkedIn Sales Navigator
Why it works: useful to find technical founders, gen-2 leaders, plant heads, ERP managers and hiring activity.  
Limitation: self-reported and sometimes inflated.

## Automation Plan

### Data fields to collect automatically

- Company name
- Website
- City and operational location
- Segment tag
- Products/services
- Certifications
- Decision-maker names
- LinkedIn/company activity
- Hiring signal
- Revenue estimate
- Ownership flags
- Source URLs

### Automated qualification

1. Scrape official website pages: Home, About, Products, Certifications, Careers, News, Contact.
2. Apply hard rejection rules:
   - no website
   - website looks parked or inactive
   - trader/distributor/importer language
   - revenue above Rs.500Cr
   - PE/subsidiary/large group control
3. Use LLM scoring prompt for C3-C8 with evidence extraction.
4. Store every score with source URL and confidence level.
5. Route low-confidence or borderline rows to human QA.

## Quality Control

### Auto-QA flags

- C3 evidence only says ISO 9001 → flag as inflated differentiation
- C6 evidence older than 2 years → flag as stale
- no explicit plant/facility/product evidence → flag E1 risk
- revenue unknown + company appears large → flag revenue risk
- words like trading, imports, dealer, distributor → possible auto-reject

### Human QA

- manually review all A-band companies with missing revenue
- manually review all C-band borderline companies
- spot-check 10% of clean B-band rows
- verify top 200 priority accounts deeply before outreach

## Weekly Plan

### Week 1 — Build Universe

- Download DSIR, BSE SME, NSE Emerge and certification lists.
- Scrape expo exhibitor directories.
- Pull association member directories.
- Deduplicate names using fuzzy matching and CIN where available.
- Target output: 3500-4000 raw companies.

### Week 2 — Scrape and Pre-filter

- Discover websites for missing companies.
- Scrape relevant pages.
- Remove distributors, inactive websites, large groups and obvious non-producers.
- Target output: 2200-2500 screenable companies.

### Week 3 — Score and Re-score

- Score all companies using an LLM evidence prompt.
- Re-score borderline cases using a stronger model.
- Add confidence flags and source links.
- Target output: 1200-1400 first-pass qualified companies.

### Week 4 — Human QA and Finalization

- Review borderline and low-confidence rows.
- Verify revenue and ownership for top targets.
- Produce final 1000-company CSV.
- Add personalization hooks for top 200.
- Prepare methodology and source breakdown.

## Expected Yield

| Stage | Count | Yield |
|---|---:|---:|
| Raw universe | 4000 | 100% |
| After hard filters | 2500 | 62% |
| First-pass LLM qualified | 1300 | 32% of universe |
| QA-verified final | 1000 | 25% of universe |

## Final Deliverables

1. Master CSV of 1000 verified companies.
2. Priority 200 outreach list with personalization hooks.
3. Methodology document.
4. Code repository with scraping/scoring scripts.
5. Source-wise yield report to improve future sourcing.
