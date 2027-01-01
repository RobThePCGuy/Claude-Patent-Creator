# Privacy Policy

Last updated: January 1, 2027

This covers the Patent Creator plugin for Claude and the Patent Creator tools it uses, both made by Rob Adams (RobThePCGuy). Patent Creator Studio is a separate app and isn't covered here.

## The short version

I don't collect your data. There's no account, no tracking and no server of mine. Your drafts stay on your computer. When you ask for a search, your search terms go to the search service you use.

## What it reads

The plugin works with what you give Claude: your description of the invention, files you point it to, and details a patent application needs. Those can include personal data, such as inventor names, home city and mailing address.

## What it saves, and where

Everything is saved on your own computer:

- drafts, reports and drawings, which can include inventor names and addresses
- your settings and any API keys you save, in a settings file in your user folder
- the downloaded rulebooks and the search index built from them

The tools also write log messages, and these can include your search terms. Claude Code may keep those messages in its own log files on your computer.

None of this is sent to me. It stays until you delete it.

## What leaves your computer

**Claude.** What you type, and the files Claude reads, go to Anthropic like any other Claude conversation. [Anthropic's privacy policy](https://www.anthropic.com/legal/privacy) covers that. Claude may also use its own web search.

**Search services.** When a search runs, its terms, patent numbers or filters go to the service that answers it:

| Service | Used for | When |
|---|---|---|
| SerpApi | Google Patents search | If you add a key |
| European Patent Office (OPS) | Patent search and patent text | If you add a key |
| Google BigQuery | Patent search | If you turn it on |
| USPTO Open Data Portal | US application records | If you add a key |
| OpenAlex, Semantic Scholar, arXiv, Crossref | Published papers | When you search for papers |
| Internet Archive | When a web page was first public | When you check a page's history; the page's address is sent |
| Anthropic or OpenAI API | Rewording a rule search to find more | Off unless you turn it on and add a key |

If you add a key, it goes to the service it belongs to. Each service can see your internet address and has its own privacy policy.

**Downloads.** Setup downloads the rulebooks from the USPTO, the European Patent Office and WIPO, the search models from Hugging Face, and software from its usual download sites. Your invention isn't part of those requests.

The rule search and the automated checks run on your computer.

## If your idea isn't filed yet

Search terms can give an idea away. Keep them general enough that they don't describe the whole invention.

## Deleting your data

Delete the draft files and the tools' data and settings folders. Running `patent-creator health` shows where the data folder is, and `patent-creator config path` shows the settings file. To delete something a search service has kept, contact that service.

## Children

The plugin isn't meant for anyone under 18.

## Changes

Updates to this page appear here, and the full history is public on GitHub.

## Questions

[Open an issue](https://github.com/RobThePCGuy/Claude-Patent-Creator/issues). Issues are public, so don't post invention details or personal information there.
