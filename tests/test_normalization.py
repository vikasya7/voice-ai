from datetime import date

from app.voice.normalization import (
    normalize_phone,
    normalize_booking_phone,
    normalize_time,
    normalize_date,
)


def test_phone():
    assert normalize_phone("987-654-3210") == "9876543210"

    assert (
        normalize_phone(
            "one two three four five six seven eight nine zero"
        )
        == "1234567890"
    )


def test_booking_phone_accepts_indian_country_code():
    assert normalize_booking_phone("9876543210") == "9876543210"
    assert normalize_booking_phone("+91 98765 43210") == "9876543210"
    assert normalize_booking_phone("919876543210") == "9876543210"
    assert normalize_booking_phone("12345") is None
    assert normalize_booking_phone("449876543210") is None


def test_time():

    assert normalize_time("5 PM") == "17:00"

    assert normalize_time("5 p.m.") == "17:00"

    assert normalize_time("6 PM") == "18:00"

    assert normalize_time("six in the evening") == "18:00"

    assert normalize_time("10 AM") == "10:00"

    assert normalize_time("6:30 PM") == "18:30"

    assert normalize_time("half past six") == "06:30"

    assert normalize_time("half past six in the evening") == "18:30"

    assert normalize_time("quarter past five") == "05:15"

    assert normalize_time("quarter past five PM") == "17:15"
    assert normalize_time("1-2-3-4-5-6-7-8-9-0") is None
    assert normalize_time("1234567890") is None
    assert normalize_time("haircut") is None


def test_date():

    today = date(2026, 10, 3)

    assert (
        normalize_date("today", today)
        == "2026-10-03"
    )

    assert (
        normalize_date("tomorrow", today)
        == "2026-10-04"
    )

    assert (
        normalize_date("Monday", today)
        == "2026-10-05"
    )


def test_date_should_not_be_time():
    assert normalize_time("October 5") is None
    assert normalize_time("December 12") is None

def test_spoken_email():
    from app.voice.normalization import normalize_spoken_email, spell_booking_email

    assert normalize_spoken_email("My email is v i k a s at the rate gmail dot com.") == "vikas@gmail.com"
    assert normalize_spoken_email("v one two एट gmail डॉट com") == "v12@gmail.com"
    assert normalize_spoken_email("Contact me at demo+booking@example.test.") == "demo+booking@example.test"
    assert normalize_spoken_email("demo underscore booking at example dot test") == "demo_booking@example.test"
    assert normalize_spoken_email("demo y a a one eight at gmail dot com") == "demoyaa18@gmail.com"
    assert normalize_spoken_email("demo y a a 18@gmail.com") == "demoyaa18@gmail.com"
    assert spell_booking_email("demoyaa18@gmail.com") == "D, E, M, O, Y, A, A, one, eight, at gmail dot com"
    assert normalize_spoken_email("someone at gmail") is None
    assert normalize_spoken_email("a..b@example.test") is None
    assert normalize_spoken_email("one@example.test or two@example.test") is None



def test_iso_date_with_time():
    assert normalize_date("2030-12-06 at 8 PM", date(2026, 12, 4)) == "2030-12-06"
    assert normalize_date("1-2-3-4-5-6-7-8-9-0", date(2026, 12, 4)) is None
