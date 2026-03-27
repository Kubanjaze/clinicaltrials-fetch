"""Phase 86 — ClinicalTrials.gov: Query recruiting studies for a drug target."""
import sys
import os

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

import argparse
import requests
import pandas as pd


API_URL = "https://clinicaltrials.gov/api/v2/studies"


def query_trials(query: str, status: str, limit: int) -> pd.DataFrame:
    """Query ClinicalTrials.gov v2 API."""
    params = {
        "query.term": query,
        "filter.overallStatus": status,
        "pageSize": limit,
    }
    resp = requests.get(API_URL, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    studies = data.get("studies", [])
    if not studies:
        print("No studies found.")
        return pd.DataFrame()

    print(f"Found {len(studies)} studies (total: {data.get('totalCount', '?')})")

    rows = []
    for study in studies:
        proto = study.get("protocolSection", {})
        ident = proto.get("identificationModule", {})
        status_mod = proto.get("statusModule", {})
        design = proto.get("designModule", {})
        cond_mod = proto.get("conditionsModule", {})
        arms_mod = proto.get("armsInterventionsModule", {})

        # Extract interventions
        interventions = arms_mod.get("interventions", []) if arms_mod else []
        intervention_names = [i.get("name", "") for i in interventions[:3]]

        rows.append({
            "nct_id": ident.get("nctId", ""),
            "title": ident.get("briefTitle", ""),
            "status": status_mod.get("overallStatus", ""),
            "phase": ", ".join(design.get("phases", [])) if design.get("phases") else "N/A",
            "conditions": "; ".join(cond_mod.get("conditions", [])[:3]) if cond_mod else "",
            "interventions": "; ".join(intervention_names),
        })

    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(
        description="Query ClinicalTrials.gov for studies matching a search term.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--query", default="KRAS G12C", help="Search query")
    parser.add_argument("--status", default="RECRUITING", help="Trial status filter")
    parser.add_argument("--limit", type=int, default=20, help="Max results")
    args = parser.parse_args()

    os.makedirs("output", exist_ok=True)

    print(f"Querying ClinicalTrials.gov: '{args.query}' (status={args.status})...")
    df = query_trials(args.query, args.status, args.limit)

    if df.empty:
        print("No data returned. Exiting.")
        return

    # Display
    for _, row in df.iterrows():
        print(f"\n{row['nct_id']} | {row['phase']}")
        print(f"  {row['title']}")
        print(f"  Conditions: {row['conditions']}")
        if row['interventions']:
            print(f"  Interventions: {row['interventions']}")

    csv_path = "output/clinical_trials.csv"
    df.to_csv(csv_path, index=False)
    print(f"\nSaved {len(df)} trials to {csv_path}")


if __name__ == "__main__":
    main()
