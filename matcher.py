"""FreeAI-powered job matching."""

from __future__ import annotations

import os
from typing import Dict, Any

import requests  # type: ignore


FREEAI_API_BASE = "https://api.freeai.com/v1"
FREEAI_MODEL = "freeai-pro"


_MATCH_PROMPT = (
    "You are an AI job matcher. Given the candidate profile and the job description below, "
    "assign a relevance score from 0 to 100. Reply with only the number.\n\n"
    "Candidate profile: {profile}\n\n"
    "Job description: {description}\n\n"
    "Score (0-100):"
)


def _call_freeai(messages: list[dict]) -> str:
    """Call the FreeAI chat completion endpoint and return the content of the first choice."""
    api_key = os.getenv("FREEAI_API_KEY")
    if not api_key:
        raise RuntimeError("FREEAI_API_KEY environment variable not set")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": FREEAI_MODEL,
        "messages": messages,
        "temperature": 0.0,
    }

    resp = requests.post(f"{FREEAI_API_BASE}/chat/completions", headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()


def compute_match_score(job_description: str, candidate_profile: Dict[str, Any]) -> float:
    """Use FreeAI to compute a relevance score (0-100) for a job vs candidate.

    Args:
        job_description: full text of the job description.
        candidate_profile: dict with skills, experience, preferences, etc.

    Returns:
        float score between 0 and 100.
    """
    profile_text = "\n".join(
        f"{k}: {v}" for k, v in candidate_profile.items()
    )
    prompt = _MATCH_PROMPT.format(profile=profile_text, description=job_description)

    messages = [{"role": "user", "content": prompt}]
    try:
        response_text = _call_freeai(messages)
        score = float(response_text)
    except Exception:
        # Fallback if the model returns unexpected text
        return 0.0

    # Clamp to valid range
    return max(0.0, min(100.0, score))


def evaluates_virtual_interview(job_description: str) -> bool:
    """Determine if the job supports virtual interviews based on description using FreeAI.

    Args:
        job_description: job description text.

    Returns:
        True if virtual interview is supported, else False.
    """
    api_key = os.getenv("FREEAI_API_KEY")
    if not api_key:
        return False

    FREEAI_VI_BASE = "https://api.freeai.com/v1"
    vi_prompt = (
        "Does the following job description support virtual interviews? Answer only 'yes' or 'no'.\n\n"
        f"{job_description}\n\nAnswer:"
    )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": FREEAI_MODEL,
        "messages": [{"role": "user", "content": vi_prompt}],
        "temperature": 0.0,
    }

    try:
        resp = requests.post(f"{FREEAI_VI_BASE}/chat/completions", headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        answer = data["choices"][0]["message"]["content"].strip().lower()
        return "yes" in answer
    except Exception:
        return False