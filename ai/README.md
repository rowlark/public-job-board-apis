# Search jobs from Claude, ChatGPT or Cursor

Add this address as a custom connector (MCP server). It asks you to sign in to Apify the first time.

```
https://mcp.apify.com/?tools=rowlark/career-page-jobs-scraper
```

Claude Code:

```
claude mcp add --transport http career-site-jobs "https://mcp.apify.com/?tools=rowlark/career-page-jobs-scraper"
```

Cursor and other apps with a settings file:

```json
{
  "mcpServers": {
    "career-site-jobs": { "url": "https://mcp.apify.com/?tools=rowlark/career-page-jobs-scraper" }
  }
}
```

Then ask: "Find remote data engineer jobs in Germany from the last 7 days, with pay."

A search costs about $2 per 1,000 jobs, billed by Apify. A free account's monthly credit covers small ones.
