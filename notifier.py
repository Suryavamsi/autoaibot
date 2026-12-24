"""Telegram notifications for application updates."""

from __future__ import annotations

import asyncio
from typing import Dict, Any


async def send_message(message: str) -> None:
    """
    Send a text message via Telegram bot.

    Args:
        message: The message body to send.
    """
    # Placeholder – implement Telegram Bot API call here
    print(f"[Telegram] {message}")


async def notify_application(
    title: str,
    company: str,
    score: float,
    url: str,
    status: str = "submitted",
) -> None:
    """
    Send an application notification.

    Args:
        title: Job title.
        company: Company name.
        score: Match score (0-100).
        url: Job application URL.
        status: Application status (e.g., submitted, pending).
    """
    msg = (
        f"*New Application*\n"
        f"*Title:* {title}\n"
        f"*Company:* {company}\n"
        f"*Match Score:* {score:.1f}/100\n"
        f"*Status:* {status}\n"
        f"*Link:* {url}"
    )
    await send_message(msg)