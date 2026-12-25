# New hiring leads by email, with n8n

`hiring-leads.json` searches company career sites every weekday and emails you the companies that just started hiring for a role.

1. In n8n, import `hiring-leads.json` into a new workflow.
2. In **Find new jobs**, add a Bearer Auth credential with your Apify API token.
3. In **Email the list**, add your SMTP details.
4. In **Settings**, fill in job titles, places and your address.
5. Run it once by hand, then publish it.

The template is free. The search costs about $2 per 1,000 jobs, and `maxSpendUsd` caps each run.
