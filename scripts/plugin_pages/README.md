# Patent Creator

Guided patent drafting, prior-art search and rule checks for Claude Code.

> **Not using Claude Code? Get [Patent Creator Studio](https://github.com/PatentCreatorStudio/Patent-Creator-Studio/releases).** It's a free desktop app for Mac and Windows that walks you through the same work one step at a time, with no terminal and no Python setup.

> **This is a beta, and it can be wrong.** It writes drafts for a registered patent attorney or agent to review. It doesn't give legal advice, and it doesn't file anything. A clean report doesn't mean your application is ready to file, so have a professional check it first. Found a problem? [Report it here](https://github.com/RobThePCGuy/Claude-Patent-Creator/issues).

## What it does

- **Search for prior art.** Look for existing patents close to your idea before you spend money on it.
- **Draft an application.** Go from a description to claims, a specification and drawings that a professional can review.
- **Check a draft.** Review claims, specification and formalities against US, European and international (PCT) rules.
- **Look up the rules.** Ask a patent-rule question and get the passage it came from.

## What you need

This plugin holds the instructions Claude follows. The searches and checks are done by a separate free program, the Patent Creator tools, which you install once on your computer. Follow [Step 1 of the Quick Start](https://github.com/RobThePCGuy/Claude-Patent-Creator#quick-start). Setup can take up to 45 minutes, most of it waiting.

Until the tools are installed, Claude can explain and draft, but it can't run the patent searches or the automated checks.

Patent search also needs a free key from SerpApi or the European Patent Office. Step 3 of the Quick Start covers it.

## Try it

- `/patent-creator:create-patent` walks you from an idea to a US draft.
- `/patent-creator:search-prior-art` looks for patents close to yours.
- `/patent-creator:review-claims` checks claims you already have.
- Or just ask: "Search MPEP for claim definiteness requirements."

## What leaves your computer

The plugin itself has no server, no hooks and no tracking. Claude reads what you give it, as in any Claude conversation. When you ask for a search, the Patent Creator tools send the search terms to the service that answers it:

- SerpApi, for Google Patents
- the European Patent Office's OPS service
- Google BigQuery, if you turn it on
- the USPTO's Open Data Portal, if you turn it on
- OpenAlex, Semantic Scholar, arXiv and Crossref, for published papers
- the Internet Archive, to check when a web page was first public
- Anthropic's or OpenAI's API, to reword rule searches, only if you turn it on

An idea that isn't filed yet is worth being careful with. Keep search terms general enough that they don't give away the invention.

The rule search and the automated checks run on your computer. Setup downloads the rulebooks from the USPTO, the European Patent Office and WIPO, and the search models from Hugging Face.

Drafts can include inventor names and addresses. They're saved on your computer, and none of it is sent to the developer. The full details are in the [privacy policy](https://github.com/RobThePCGuy/Claude-Patent-Creator/blob/main/PRIVACY.md).

## Source

The full project, with the tools' source code, is at [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator). MIT license.
