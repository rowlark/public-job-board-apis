# Public job board APIs

Most companies publish their open jobs through their hiring system (ATS), and many of those systems have a public feed. This is a list of 14 that need no key and no login, with what to know about each, and a small script that reads five of them.

## The addresses

Replace `{company}` with the company's ID on that system.

| System | Address | Good to know |
|---|---|---|
| **Greenhouse** | `https://boards-api.greenhouse.io/v1/boards/{company}/jobs` | Add `?content=true` for the full ads |
| **Lever** | `https://api.lever.co/v0/postings/{company}?mode=json` | European accounts are on `api.eu.lever.co` |
| **Ashby** | `https://api.ashbyhq.com/posting-api/job-board/{company}` | Add `?includeCompensation=true` for pay |
| **Workday** | `POST https://{company}.{wd}.myworkdayjobs.com/wday/cxs/{company}/{site}/jobs` | 20 jobs a page |
| **SmartRecruiters** | `https://api.smartrecruiters.com/v1/companies/{company}/postings` | 100 a page. Unknown companies return an empty list |
| **Workable** | `https://apply.workable.com/api/v1/widget/accounts/{company}?details=true` | Slows down fast callers |
| **Recruitee** | `https://{company}.recruitee.com/api/offers/` | Full ads included |
| **BambooHR** | `https://{company}.bamboohr.com/careers/list` | Dates and ads need `/careers/{id}/detail` |
| **Rippling** | `https://api.rippling.com/platform/api/ats/v1/board/{company}/jobs` | Dates and ads need one more request per job |
| **Personio** | `https://{company}.jobs.personio.de/xml` | XML. Add `?language=en` for English |
| **Teamtailor** | `https://{company}.teamtailor.com/jobs.json` | JSON feed, in pages |
| **Breezy** | `https://{company}.breezy.hr/json` | No ad text |
| **Pinpoint** | `https://{company}.pinpointhq.com/postings.json` | Full ads included |
| **Gem** | `https://api.gem.com/job_board/v0/{company}/job_posts/` | Full ads included |

**Finding a company's ID:** open its careers page and look at where the job links go. In `job-boards.greenhouse.io/stripe`, the ID is `stripe`.

## Names that trip people up

| System | Title | Date posted | Pay |
|---|---|---|---|
| Greenhouse | `title` | `first_published`, not `updated_at` | In the ad, or `pay_input_ranges` on one job |
| Lever | `text` | `createdAt`, in milliseconds | `salaryRange` |
| Ashby | `title` | `publishedAt` | `compensation.summaryComponents` |
| Workday | `title` | `postedOn`, as "Posted 3 Days Ago" | In the ad |
| SmartRecruiters | `name` | `releasedDate` | In the ad |
| Recruitee | `title` | `published_at` | `salary` |

## The script

`jobs.py` reads Greenhouse, Lever, Ashby, SmartRecruiters and Recruitee boards and gives every job the same fields. Python 3.9 or newer, nothing to install.

```
python jobs.py greenhouse:stripe ashby:ramp lever:palantir > jobs.json
```

## Being a good guest

- A few requests a second is fine for most systems. Slow down when you get a 429 answer.
- Keep what you've read, so you don't ask twice.
- These feeds hold job ads, not people. Keep it that way.

## Longer guides

[Greenhouse](https://rowlark.netlify.app/guides/greenhouse-job-board-api.html), [Lever](https://rowlark.netlify.app/guides/lever-postings-api.html), [Ashby](https://rowlark.netlify.app/guides/ashby-job-board-api.html), [Workday](https://rowlark.netlify.app/guides/workday-jobs-api.html), and [how to tell which system a company uses](https://rowlark.netlify.app/guides/which-ats-does-a-company-use.html).

## If you'd rather not build it

We also make a paid tool that searches 31,000+ of these boards at once by title, place, pay or skill: [Career Site & ATS Jobs API](https://apify.com/rowlark/career-page-jobs-scraper) on Apify, about $2 per 1,000 jobs. It works from [n8n](n8n) and from [Claude, ChatGPT and Cursor](ai).

## Corrections

Found a system that's missing, or an address that changed? Open an issue or a pull request.

MIT license. Not connected to the companies named here.
