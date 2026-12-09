#!/usr/bin/env python3
"""
A simple script to print the current Hijri date in "DD MonthName YYYY" format.
Requires: pip install hijridate
"""

from datetime import datetime
from hijridate import Gregorian

HIJRI_MONTHS = [
    "Muharram",
    "Safar",
    "Rabi ul-Awwal",
    "Rabi ul-Sani",
    "Jamadi ul-Awwal",
    "Jamadi ul-Sani",
    "Rajab",
    "Shaban",
    "Ramadan",
    "Shawwal",
    "Zul Qadah",
    "Zul Hijjah",
]


def main():
    now = datetime.now()

    hijri = Gregorian(now.year, now.month, now.day).to_hijri()

    month_name = HIJRI_MONTHS[hijri.month - 1]
    print(f"{hijri.day} {month_name} {hijri.year}")


if __name__ == "__main__":
    main()
