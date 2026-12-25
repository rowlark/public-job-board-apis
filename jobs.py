#!/usr/bin/env python3
"""Open jobs from public job boards, in one format. Python 3.9+, nothing to install.

    python jobs.py greenhouse:stripe ashby:ramp lever:palantir > jobs.json
"""
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

AGENT = "public-job-board-apis (https://github.com/rowlark/public-job-board-apis)"


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def job(title, place, posted, url, team=None, pay=None):
    return {"title": title, "location": place, "department": team, "pay": pay, "posted": posted, "url": url}


def greenhouse(company):
    for j in get(f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs?content=true")["jobs"]:
        teams = j.get("departments") or [{}]
        yield job(j["title"], (j.get("location") or {}).get("name"), j.get("first_published"), j.get("absolute_url"), teams[0].get("name"))


def lever(company):
    for j in get(f"https://api.lever.co/v0/postings/{company}?mode=json"):
        about, pay = j.get("categories") or {}, j.get("salaryRange")
        # Lever counts in milliseconds since 1970.
        posted = datetime.fromtimestamp(j["createdAt"] / 1000, timezone.utc).isoformat() if j.get("createdAt") else None
        yield job(j["text"], about.get("location"), posted, j.get("hostedUrl"), about.get("team"),
                  f"{pay.get('currency')} {pay.get('min')} to {pay.get('max')}" if pay else None)


def ashby(company):
    for j in get(f"https://api.ashbyhq.com/posting-api/job-board/{company}?includeCompensation=true")["jobs"]:
        yield job(j["title"], j.get("location"), j.get("publishedAt"), j.get("jobUrl"), j.get("department"),
                  (j.get("compensation") or {}).get("compensationTierSummary"))


def smartrecruiters(company):
    start = 0
    while True:
        page = get(f"https://api.smartrecruiters.com/v1/companies/{company}/postings?limit=100&offset={start}")
        for j in page["content"]:
            place = j.get("location") or {}
            yield job(j["name"], ", ".join(filter(None, [place.get("city"), (place.get("country") or "").upper()])), j.get("releasedDate"),
                      f"https://jobs.smartrecruiters.com/{company}/{j['id']}", (j.get("department") or {}).get("label"))
        start += 100
        if start >= page["totalFound"]:
            return


def recruitee(company):
    for j in get(f"https://{company}.recruitee.com/api/offers/")["offers"]:
        yield job(j["title"], j.get("location"), j.get("published_at"), j.get("careers_url"), j.get("department"))


BOARDS = {f.__name__: f for f in (greenhouse, lever, ashby, smartrecruiters, recruitee)}


def main(names):
    found = []
    for name in names:
        board, _, company = name.partition(":")
        if board not in BOARDS or not company:
            sys.exit(f"Write it as system:company, such as greenhouse:stripe. Known systems: {', '.join(BOARDS)}.")
        try:
            jobs = [{"company": company, "source": board, **j} for j in BOARDS[board](company)]
        except urllib.error.HTTPError as error:
            print(f"{name}: {'no such board' if error.code == 404 else error}", file=sys.stderr)
            continue
        print(f"{name}: {len(jobs)} open jobs", file=sys.stderr)
        found += jobs
    json.dump(found, sys.stdout, indent=2, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main(sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
