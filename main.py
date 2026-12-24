"""Main workflow and scheduler for AutoAIBot."""

from __future__ import annotations

import logging
import sys
from datetime import datetime

from fetcher import fetch_jobs, filter_jobs
from matcher import compute_match_score, evaluates_virtual_interview
from applier import apply_to_job, close_browser
from notifier import notify_application
from config import (
    GEMINI_API_KEY,
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID,
    PREFERRED_LOCATIONS,
    PREFERRED_WORK_MODES,
    SCHEDULER_INTERVAL_HOURS,
)

# ---------------------------------------------------------------------------
# Setup basic logging
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s – %(message)s",
    stream=sys.stdout,
)
log = logging.getLogger("autoaibot")


# ---------------------------------------------------------------------------
# Candidate profile – in a real app this would be loaded from the resume file.
# ---------------------------------------------------------------------------
CANDIDATE_PROFILE = {
    "skills": ["Python", "FastAPI", "PostgreSQL", "Docker", "AWS"],
    "experience_years": 3,
    "preferred_roles": ["Software Developer", "Backend Engineer"],
    "location_preferences": PREFERRED_LOCATIONS,
    "work_mode_preferences": PREFERRED_WORK_MODES,
}


def discovery_cycle() -> None:
    """Run one full discovery‑filter‑match‑notify‑apply cycle."""
    log.info("🔍 Starting job discovery cycle – %s", datetime.utcnow())

    # 1️⃣ Fetch jobs (keywords can be tuned per role)
    raw_jobs = fetch_jobs(keywords=["Python", "Remote", "Hyderabad"])
    log.info("Fetched %d raw job listings", len(raw_jobs))

    # 2️⃣ Filter by location / work‑mode preferences
    filtered = filter_jobs(raw_jobs, {
        "locations": PREFERRED_LOCATIONS,
        "work_modes": PREFERRED_WORK_MODES,
    })
    log.info("After filtering: %d jobs", len(filtered))

    # 3️⃣ AI evaluation & application
    for job in filtered:
        try:
            description = job.get("description", "")
            if not description:
                continue

            # Match score (0‑100)
            score = compute_match_score(description, CANDIDATE_PROFILE)
            log.info("Job %s – match score %.1f", job.get("title"), score)

            # Virtual‑interview check
            virtual_support = evaluates_virtual_interview(description)
            log.info("Virtual interview support: %s", virtual_support)

            # Apply only if score meets a threshold and virtual interview is supported
            THRESHOLD = 70
            if score >= THRESHOLD and virtual_support:
                log.info("✅ Applying to %s (score %.1f)", job.get("title"), score)
                applied = apply_to_job(job)
                status = "submitted" if applied else "failed"
                await notify_application(
                    title=job.get("title", "Unknown"),
                    company=job.get("company", "Unknown"),
                    score=score,
                    url=job.get("url", ""),
                    status=status,
                )
            else:
                log.info("⏭️ Skipping %s (score %.1f < %d)", job.get("title"), score, THRESHOLD)
        except Exception as exc:
            log.exception("Error processing job %s: %s", job.get("title"), exc)

    log.info("✅ Discovery cycle completed – %s", datetime.utcnow())


def main() -> None:
    """Entry point: run an immediate cycle then schedule recurring runs."""
    log.info("🚀 AutoAIBot starting…")

    # Run the first cycle right away
    discovery_cycle()

    # TODO: Integrate with APScheduler for recurring runs every SCHEDULER_INTERVAL_HOURS
    # Example:
    # from apscheduler.schedulers.blocking import BlockingScheduler
    # scheduler = BlockingScheduler()
    # scheduler.add_job(discovery_cycle, "interval", hours=SCHEDULER_INTERVAL_HOURS)
    # scheduler.start()

    log.info(
        "Scheduler integration pending – re‑run after configuring APScheduler."
    )


if __name__ == "__main__":
    main()