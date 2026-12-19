"""Expiry date logic for products (SD-5)."""

import calendar
from datetime import date

EXPIRES_SOON_DAYS = 30


def add_months(start: date, months: int) -> date:
    """Adds whole months to a date, e.g. 31 Jan + 1 month = 28/29 Feb."""
    month_index = start.month - 1 + months
    year = start.year + month_index // 12
    month = month_index % 12 + 1
    day = min(start.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def expiry_date(opened_on: date, months_after_opening: int) -> date:
    return add_months(opened_on, months_after_opening)


def expiry_status(expires_on: date, today: date | None = None) -> str:
    today = today or date.today()
    days_left = (expires_on - today).days
    if days_left < 0:
        return "expired"
    if days_left < EXPIRES_SOON_DAYS:
        return "expires_soon"
    return "ok"
