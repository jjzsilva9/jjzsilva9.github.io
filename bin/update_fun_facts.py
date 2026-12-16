#!/usr/bin/env python3
"""Refresh the Goodreads fields in _data/fun_facts.yml.

- books_read / books_year: from the public "Year in Books" page for the current year.
- current_book*: of the books on the profile's "Currently Reading" list, the one
  with the most recent activity: either started, or given a progress update.
  Books also shelved as "paused" are skipped.

Goodreads sometimes serves a page without the content, so fetches are retried.
If one still fails, the last good values are reused: each run publishes what it
found to assets/fun_facts.json, and the next run reads that back from the live
site. The values in _data/fun_facts.yml are only used if that is missing too.
Failures exit 0, so this never breaks the site build. Standard library only.
"""

import datetime
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

USER_ID = "121501165"
PROFILE_URL = f"https://www.goodreads.com/user/show/{USER_ID}"
YEAR_URL = "https://www.goodreads.com/user/year_in_books/{year}/" + USER_ID
ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "_data" / "fun_facts.yml"
PUBLISHED_FILE = ROOT / "assets" / "fun_facts.json"
PUBLISHED_URL = "https://jjzsilva9.github.io/assets/fun_facts.json"
COUNT_KEYS = ("books_read", "books_year")
BOOK_KEYS = ("current_book", "current_book_author", "current_book_url")
RETRY_WAITS = (15, 30, 60)  # seconds between attempts
DATE = re.compile(r">\s*([A-Z][a-z]{2} \d{1,2}, \d{4} \d{1,2}:\d{2}[AP]M)\s*</a>")
UA = "Mozilla/5.0 (compatible; personal-site-build)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def with_retries(name, func):
    """Call func until it returns something; None if every attempt fails."""
    for attempt in range(len(RETRY_WAITS) + 1):
        if attempt:
            time.sleep(RETRY_WAITS[attempt - 1])
        try:
            result = func()
            if result is not None:
                return result
            print(f"fun facts: {name} not found in page (attempt {attempt + 1})")
        except Exception as e:  # noqa: BLE001 - never fail the build
            print(f"fun facts: {name} fetch failed (attempt {attempt + 1}): {e}")
    return None


def last_published():
    """Values from the previous successful run, read from the live site."""
    try:
        data = json.loads(fetch(PUBLISHED_URL))
        return data if isinstance(data, dict) else {}
    except Exception as e:  # noqa: BLE001
        print(f"fun facts: no previously published values ({e})")
        return {}


def books_read(year):
    page = fetch(YEAR_URL.format(year=year))
    m = re.search(r"([\d,]+)\s*books read", re.sub(r"<[^>]+>", " ", page))
    return int(m.group(1).replace(",", "")) if m else None


def parse_current_book(page):
    start = page.find("Currently Reading</a>")
    if start < 0:
        return None
    # The section ends where the next profile box starts.
    end = page.find('class="h2Container', start)
    section = page[start : end if end > 0 else len(page)]

    best = None
    for block in section.split('<div class="Updates')[1:]:
        title = re.search(r'class="bookTitle" href="([^"]+)">([^<]+)</a>', block)
        author = re.search(r'class="authorName" href="[^"]+">([^<]+)</a>', block)
        if not title or re.search(r"(?:tag|shelf)=paused\b", block):
            continue
        # Each book shows the date it was started and, if any, its last progress update.
        dates = [datetime.datetime.strptime(d, "%b %d, %Y %I:%M%p") for d in DATE.findall(block)]
        latest = max(dates, default=datetime.datetime.min)
        if best is None or latest > best[0]:
            url = html.unescape(title.group(1))
            best = (
                latest,
                {
                    "current_book": html.unescape(title.group(2)).strip(),
                    "current_book_author": html.unescape(author.group(1)).strip() if author else "",
                    "current_book_url": url if url.startswith("http") else "https://www.goodreads.com" + url,
                },
            )
    return best[1] if best else None


def current_book():
    return parse_current_book(fetch(PROFILE_URL))


def load(path):
    """Read the flat key: value file (values are ints or JSON-style strings)."""
    lines, data = path.read_text(encoding="utf-8").splitlines(), {}
    for line in lines:
        m = re.match(r"^(\w+):\s*(.+)$", line)
        if m:
            data[m.group(1)] = json.loads(m.group(2)) if m.group(2)[0] in '"0123456789' else m.group(2)
    return lines, data


def save(path, lines, updates):
    out, seen = [], set()
    for line in lines:
        m = re.match(r"^(\w+):", line)
        if m and m.group(1) in updates:
            key = m.group(1)
            line = f"{key}: {json.dumps(updates[key], ensure_ascii=False)}"
            seen.add(key)
        out.append(line)
    out += [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in updates.items() if k not in seen]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    lines, old = load(DATA_FILE)
    year = datetime.date.today().year

    count = with_retries("books-read count", lambda: books_read(year))
    book = with_retries("current book", current_book)

    updates = {}
    previous = last_published() if count is None or book is None else {}
    if count is not None:
        updates.update(books_read=count, books_year=year)
    elif previous.get("books_year") == year:
        updates.update({k: previous[k] for k in COUNT_KEYS if k in previous})
    if book is not None:
        updates.update(book)
    else:
        updates.update({k: previous[k] for k in BOOK_KEYS if k in previous})

    if updates:
        save(DATA_FILE, lines, updates)
    final = {**old, **updates}
    published = {k: final[k] for k in COUNT_KEYS + BOOK_KEYS if k in final}
    PUBLISHED_FILE.write_text(json.dumps(published, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("fun facts:", final)
    return 0


if __name__ == "__main__":
    sys.exit(main())
