#!/usr/bin/env python3
"""
A simple script to print the current Hijri date.
Requires: pip install hijridate
"""

from datetime import datetime
from hijridate import Gregorian

def main():
    # Get current Gregorian date from the system
    now = datetime.now()
    
    # Convert to Hijri
    hijri_date = Gregorian(now.year, now.month, now.day).to_hijri()
    
    # Print in a clean format (e.g., 1446-09-01)
    # The script prints just the date, making it suitable for panel integration
    print(hijri_date.isoformat())

if __name__ == "__main__":
    main()
