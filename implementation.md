# Phase 86 — ClinicalTrials.gov (v1.0)

## Goal
Query the ClinicalTrials.gov v2 API for recruiting studies related to KRAS G12C and display results.

## CLI
```bash
PYTHONUTF8=1 python main.py --query "KRAS G12C" --status RECRUITING --limit 20
```

## Outputs
- `output/clinical_trials.csv` — trial NCT ID, title, status, phase, conditions
- Console table of matching trials

## Logic
1. GET `https://clinicaltrials.gov/api/v2/studies` with query params
2. Parse JSON response, extract study protocol sections
3. Build DataFrame with key fields
4. Save CSV

## Key Concepts
- ClinicalTrials.gov v2 REST API
- Clinical trial metadata (NCT ID, phase, conditions, interventions)

## Verification Checklist
- [ ] `--help` works
- [ ] API returns valid JSON
- [ ] CSV saved with trial data
- [ ] Console prints trial summaries

## Risks
- API may return empty results for narrow queries
- Response structure may vary by study
