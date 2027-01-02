# Privacy Policy

Last updated: January 1, 2027

This covers two things made by Rob Adams (RobThePCGuy):

- **The plugin in Claude's plugin directory.** It's written instructions only. It uses none of the search services listed below. Claude reads what you give it and uses its own web search.
- **The full Patent Creator plugin and tools from GitHub**, which you install on your computer. They can contact the services listed below.

Patent Creator Studio is a separate app and isn't covered here.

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

**Search services (full tools only).** When a search runs, its terms, patent numbers or filters go to the service that answers it:

| Service | Used for | When |
|---|---|---|
| SerpApi | Google Patents search | If you add a key |
| European Patent Office (OPS) | Patent search and patent text | If you add a key |
| Google BigQuery | Patent search | If you turn it on |
| USPTO Open Data Portal | US application records | If you add a key |
| OpenAlex, Semantic Scholar, arXiv, Crossref | Published papers | When you search for papers |
| Internet Archive | When a web page was first public | When you check a page's history; the page's address is sent |
| Anthropic or OpenAI API | Rewording a rule search to find more | Off unless you turn it on and add a key. If the claims checker can't run, this can include the full text of your claims |

If you add a key, it goes to the service it belongs to. Each service can see your internet address and has its own privacy policy.

**Downloads (full tools only).** Setup downloads the rulebooks from the USPTO, the European Patent Office and WIPO, the search models from Hugging Face, and software from its usual download sites. Your invention isn't part of those requests.

With that API option off, the rule search and the automated checks run on your computer.

## If your idea isn't filed yet

Search terms can give an idea away. Keep them general enough that they don't describe the whole invention.

## Deleting your data

Delete the draft files and the tools' data and settings folders. Running `patent-creator health` shows where the data folder is, and `patent-creator config path` shows the settings file. If you put keys in a `.env` file, delete that too. Your Claude conversations and Claude Code's log files are kept separately, so delete those in Claude or from its own folder. To delete something a search service has kept, contact that service.

## Children

The plugin isn't meant for anyone under 18.

## Changes

Updates to this page appear here, and the full history is public on GitHub.

## Questions

[Open an issue](https://github.com/RobThePCGuy/Claude-Patent-Creator/issues). Issues are public, so don't post invention details or personal information there.
