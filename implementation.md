# Phase 86 — ClinicalTrials.gov (v1.1)

## Goal
Query the ClinicalTrials.gov v2 API for recruiting studies related to KRAS G12C and display results.

## CLI
```bash
PYTHONUTF8=1 python main.py --query "KRAS G12C" --status RECRUITING --limit 20
```

## Outputs
- `output/clinical_trials.csv` — 20 trial records with NCT ID, title, phase, conditions, interventions
- Console display of each trial

## Logic
1. GET `https://clinicaltrials.gov/api/v2/studies` with query/status/limit params
2. Parse protocolSection for identification, status, design, conditions, interventions
3. Build DataFrame, save CSV

## Key Concepts
- ClinicalTrials.gov v2 REST API
- Clinical trial metadata extraction (NCT ID, phase, conditions, interventions)

## Verification Checklist
- [x] `--help` works
- [x] API returns valid JSON with 20 studies
- [x] CSV saved with trial data
- [x] Console prints trial summaries

## Results
- 20 recruiting KRAS G12C trials retrieved
- Key drugs: sotorasib, adagrasib, divarasib, D3S-001, BBO-8520
- Mix of Phase 1 through Phase 3 trials
- Combinations with pembrolizumab and chemotherapy common

## Deviations
- totalCount not always present in response (shows "?")

## Risks
- API may return empty for narrow queries
- Response structure varies by study (handled with .get() defaults)
