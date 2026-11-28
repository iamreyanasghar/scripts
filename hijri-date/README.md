# Hijri Date

🌙 A simple, precise, and efficient Python script that prints the current **Hijri date**. Designed to work as an **XFCE Generic Monitor** panel item or in any CLI context.

---

## Features

- 🕌 Accurate Hijri date using the **Umm al-Qura** calendar
- ⚡ Fast and lightweight — prints a single line
- 🖥️ Perfect for **XFCE Generic Monitor** panel integration
- 🪶 Minimal dependency (`hijridate`)

---

## Requirements

- **Python 3.6+**
- **`hijridate`** library

Install it with:

```bash
pip install hijridate
```

Or if you prefer system-wide:

```bash
pip install --user hijridate
```

---

## Installation

```bash
git clone https://github.com/iamreyanasghar/scripts.git
cd scripts/hijri-date
chmod +x hijri-date.py
```

---

## Usage

### 1. Run manually

```bash
./hijri-date.py
```

Example output:

```
1446-09-01
```

The output is the Hijri date in `YYYY-MM-DD` format.

### 2. Use in an XFCE Generic Monitor

1. **Right-click your XFCE panel** → **Panel** → **Add New Items…**
2. Select **Generic Monitor** → **Add** → **Close**
3. Right-click the new item → **Properties**
4. Configure:

   | Setting | Value |
   |---------|-------|
   | **Command** | `/home/reyan/scripts/hijri-date/hijri-date.py` |
   | **Update period (s)** | `3600` (hourly) or `60` for faster midnight refresh |
   | **Label** | Leave empty (script prints its own text) |

5. Go to the **Advanced** tab and make sure:
   - ✅ **Use standard input** is **unchecked**
   - ✅ **Use standard error** is **unchecked**

6. Click **Close**. Your panel will now show the current Hijri date.

---

## How It Works

- The script gets the current **Gregorian date** from the system clock.
- It converts that date to **Hijri** using the `hijridate` library, which follows the **Umm al-Qura** calendar.
- It prints the result as `YYYY-MM-DD`.

---

## Notes

- The `hijridate` library uses the **Umm al-Qura** calendar, the official calendar of Saudi Arabia.
- This may differ by **one day** from local moon-sighting in your region. If precision by local sighting is required, consider a region-specific library or adjustment.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError: No module named 'hijridate'` | Run `pip install hijridate` |
| Panel shows nothing | Run the script manually to check for errors |
| Date seems off by one day | This is expected with Umm al-Qura vs. local sighting — adjust if needed |

---

## License

MIT License — This project is open-source. You are free to use, modify, and distribute it however you like.