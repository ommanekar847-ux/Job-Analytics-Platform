
import requests
import pandas as pd

API_URL = "https://himalayas.app/jobs/api"


def fetch_live_jobs(limit=20):
    params = {"limit": min(limit, 20)}

    response = requests.get(
        API_URL,
        params=params,
        timeout=30
    )
    response.raise_for_status()

    payload = response.json()
    jobs = payload.get("jobs", [])

    rows = []

    for job in jobs:
        rows.append({
            "job_title": job.get("title") or "Unknown",
            "company_name": job.get("companyName") or "Unknown",
            "company_type": None,
            "company_rating": None,
            "location": ", ".join(
                job.get("locationRestrictions") or ["Remote"]
            ),
            "experience_text": None,
            "work_mode": "remote",
            "employment_type": job.get("employmentType"),
            "skills_text": " ".join(
                job.get("categories") or []
            ),
            "salary_raw": (
    f"{job.get('minSalary')} - {job.get('maxSalary')}"
    if job.get("minSalary") is not None
    and job.get("maxSalary") is not None
    else (
        str(job.get("minSalary"))
        if job.get("minSalary") is not None
        else (
            str(job.get("maxSalary"))
            if job.get("maxSalary") is not None
            else None
        )
    )
),
"salary_currency": job.get("currency") or "USD",
            "posted_date": pd.to_datetime(
                job.get("pubDate"),
                unit="s",
                utc=True
            ) if job.get("pubDate") else None,
            "source_dataset": "himalayas_live",
            "external_job_id": job.get("guid"),
            "application_url": job.get("applicationLink")
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = fetch_live_jobs()

    print("Jobs fetched:", len(df))
    print(df[[
        "job_title",
        "company_name",
        "external_job_id",
        "application_url"
    ]].head())
