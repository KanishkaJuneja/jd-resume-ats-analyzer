import imaplib
import os
import re
from email import message_from_bytes
from dotenv import load_dotenv

load_dotenv()

LINKEDIN_SENDER = "jobs-noreply@linkedin.com"


def connect_to_email():
    imap_conn = imaplib.IMAP4_SSL("imap.gmail.com")
    imap_conn.login(
        os.environ["EMAIL_ADDRESS"],
        os.environ["EMAIL_PASSWORD"]
    )
    return imap_conn


def fetch_linkedin_emails(limit=5):
    imap_conn = connect_to_email()
    imap_conn.select("inbox")

    status, data = imap_conn.search(None, f'(FROM "{LINKEDIN_SENDER}")')

    if status != "OK":
        print("No emails found.")
        return []

    mail_ids = data[0].split()

    if not mail_ids:
        print("No LinkedIn emails found.")
        return []

    mail_ids = mail_ids[-limit:]

    jobs = []

    for eid in mail_ids:
        _, msg_data = imap_conn.fetch(eid, "(RFC822)")
        msg = message_from_bytes(msg_data[0][1])

        body = extract_text(msg)

        if body:
            parsed_jobs = parse_job_postings(body)
            jobs.extend(parsed_jobs)

    imap_conn.logout()

    print(f"Fetched {len(jobs)} jobs from email.")
    return jobs


def extract_text(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                return part.get_payload(decode=True).decode(errors="ignore")
    else:
        return msg.get_payload(decode=True).decode(errors="ignore")

    return ""


def parse_job_postings(text):
    """
    Parses LinkedIn job alerts formatted like:

    Title
    Company
    Location
    View job: https://...
    """

    pattern = re.compile(
        r"\n(?P<title>.+?)\n"
        r"(?P<company>.+?)\n"
        r".+?\n"
        r"View job:\s+(?P<link>https://[^\s]+)",
        re.MULTILINE
    )

    jobs = []

    for match in pattern.finditer(text):
        jobs.append({
            "title": match.group("title").strip(),
            "company": match.group("company").strip(),
            "link": match.group("link").split("?")[0],  # remove tracking params
            "source": "LinkedIn"
        })

    return jobs