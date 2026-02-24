from job_ingestion.email_reader import fetch_linkedin_emails
from job_ingestion.job_store import save_jobs

def run_ingestion():
    new_jobs = fetch_linkedin_emails(limit=10)
    print(f"Fetched {len(new_jobs)} jobs from email.")  # debugging clarity

    save_jobs(new_jobs)
    print(f"Ingested {len(new_jobs)} job entries.")

if __name__ == "__main__":
    run_ingestion()