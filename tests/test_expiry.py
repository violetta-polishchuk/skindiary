"""Unit tests for the expiry date logic (SD-5)."""

from datetime import date

from app.expiry import add_months, expiry_date, expiry_status


def test_expiry_date_twelve_months():
    assert expiry_date(date(2026, 12, 1), 12) == date(2027, 12, 1)


def test_add_months_end_of_month():
    assert add_months(date(2027, 1, 31), 1) == date(2027, 2, 28)


def test_status_ok_soon_expired():
    today = date(2027, 1, 1)
    assert expiry_status(date(2027, 6, 1), today) == "ok"
    assert expiry_status(date(2027, 1, 20), today) == "expires_soon"
    assert expiry_status(date(2026, 12, 31), today) == "expired"
