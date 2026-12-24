"""Gemini AI-powered job matching."""

from __future__ import annotations

import os
from typing import Dict, Any

# TODO: Implement Gemini API call to evaluate job description vs candidate profile.


def compute_match_score(job_description: str, candidate_profile: Dict[str, Any]) -> float:
    """
    Use Google Gemini to compute a relevance score (0-100) for a job vs candidate.

    Args:
        job_description: full text of the job description.
        candidate_profile: dict with skills, experience, preferences, etc.

    Returns:
        float score between 0 and 100.
    """
    # Placeholder return
    return 0.0


def evaluates_virtual_interview(job_description: str) -> bool:
    """
    Determine if the job supports virtual interviews based on description.

    Args:
        job_description: job description text.

    Returns:
        True if virtual interview is supported, else False.
    """
    # Placeholder return
    return False