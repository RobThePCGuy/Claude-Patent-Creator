---
name: create-patent
description: Takes an invention from a rough description, notes or source code to a draft US provisional package for a patent professional to review, or to an honest "don't file this". Use when someone wants to patent an idea, draft a patent application, or find out whether an idea is worth patenting.
---

# Create a Patent Draft

Take what the user has and produce one of two things: a draft package a registered patent attorney or agent can review quickly, or a clear explanation of why filing isn't worth it.

## Ground rules

- **An honest "no" is a good result.** "This already exists, and here it is" saves the user money. So does "you could maybe patent this, but it isn't worth it." Never talk up a weak idea.
- **Guard the user's money.** Ask whether a patent is worth owning before the long work starts, and again each time the claims get narrower.
- **Never say a draft is ready to file.** Say what was checked, what wasn't, and that a professional should review it.
- **The user is the inventor.** You search, draft and check. Don't add inventive features of your own. If something is missing, ask.
- **A web search is not a full patent search.** Follow the limits in the search-prior-art skill in every phase.
- **You aren't a lawyer**, and this isn't legal advice. Say so once at the start and in the package.

Work in order. Save each phase's result in the user's project folder when you can write files. Otherwise give it in the conversation.

## Phase 1: Understand the invention

Start from whatever the user gives you. Look for facts in the material before asking. Then ask only what you can't find:

1. What problem does it solve, and how do people solve it today?
2. How does it work, step by step or part by part?
3. Which part is new?
4. Who came up with it? Everyone who contributed to the new part counts.
5. Has anyone outside the project seen it, bought it or been offered it? When?

Question 5 matters most. In the US, an inventor generally has one year from their own first public disclosure or sale to file. In many other countries, a public disclosure before filing can end the right to a patent. Websites, demos, public code repositories, videos and sales can all count. Write down each date and where it came from. If a date is unknown, say "unknown". Don't guess. If a deadline may be close or past, tell the user straight away and suggest talking to a professional now.

If the material is source code, look for specific mechanisms that solve a technical problem in an unusual way, not for features. Check each one against the code itself, not the comments.

Write a one-page summary: the problem, how it works, what seems new, the closest existing approach, the inventors, and the disclosure dates. Ask the user to correct it before going on.

## Phase 2: Is it worth it?

Answer these plainly:

- **Could a competitor avoid it cheaply?** Name the easiest way around it.
- **Could the user tell if someone copied it?** A hidden internal process is hard to police.
- **Would anyone want to copy it?**
- **Is it the kind of thing patents struggle with?** Business methods, organizing people, and abstract ideas run on an ordinary computer often get rejected.
- **Is there a cheaper path?** Publishing the idea can help stop others from patenting it later. Keeping it secret, or just moving fast, can beat a patent.

Give a recommendation with the reason. If it's "don't", say so and let the user decide whether to continue.

## Phase 3: Look for what already exists

Follow the search-prior-art skill. Look for products, open-source projects and papers as well as patents. For software, the closest match is often a product.

Sort what you find:

- **Already done:** something shows every part of the idea. Stop, and explain.
- **Partly done:** list which parts are known. Never claim a known part by itself.
- **Not found in this search:** these parts may be worth claiming. This doesn't mean they're new.

Then ask the Phase 2 questions again about what's left, because it's now smaller than the original idea.

## Phase 4: Draft the claims

Write claims before the description. A provisional application doesn't need claims, but drafting them shows what the description has to cover.

- Build each independent claim around a part the search didn't find elsewhere.
- Put the known or optional details in dependent claims: "The method of claim 1, wherein..."
- Introduce each thing with "a" or "an", then call it "the" with exactly the same words.
- Write each claim as one sentence.
- Claim only what the user's invention does.

Check them with the review-claims skill and fix what it finds.

## Phase 5: Draft the description

Use these sections: title, cross-reference to related applications (if any), field, background, summary, brief description of the drawings, detailed description, claims, abstract.

- Someone skilled in the field must be able to make and use the invention from the description alone.
- Describe every part of every claim, using the same words as the claim.
- Ask the inventor for their preferred way of doing it, and include it.
- Describe the variations the inventor has in mind. Anything left out of a provisional can't be relied on for its date.
- If a process ends, retries or fails, describe every way that can happen.
- In the background, describe the problem. Don't write "no one has ever done this", and don't call other work "prior art".
- Keep the abstract to 150 words or fewer.

For drawings, plan each figure, number each part, and use the same number for the same part everywhere. Offer simple flowcharts or block diagrams as black-and-white line art. Every number in a drawing must appear in the description, and the other way round.

## Phase 6: Attack the draft

Read the draft as an examiner who wants to reject it:

1. Which single thing you found comes closest to showing every part of claim 1?
2. Which two or three, put together, would make it an obvious step, and why would someone combine them?
3. Is the claim really an abstract idea?
4. Could a competitor do the same thing and stay outside the claim?

If an attack works, narrow the claim and check it again. Then ask the Phase 2 questions one last time about the claims that survived.

Next, follow the review-application skill on the whole draft. Look for places where the claims, description and drawings disagree.

## Phase 7: Put the package together

Keep two sets of files apart.

**Draft for filing:** description, claims, abstract and drawings only. No notes, scores, strategy or comments about other patents.

**For the professional:**

- what the invention is, and who invented it
- disclosure and sale dates, including the unknown ones
- where you searched, the dates, the queries and the closest results
- what you checked, and what you didn't
- open questions and weak spots
- the worth-it recommendation, with the easiest way around the claims

Title it "Draft for professional review". Read `references/filing.md` before saying anything about forms, fees or how to file.

Close by telling the user what the package is, what it isn't, and the next step: have a registered patent attorney or agent review it. People with a limited income may qualify for free help through the USPTO's Patent Pro Bono Program: https://www.uspto.gov/patents/basics/using-legal-services/pro-bono/patent-pro-bono-program

If the user changes the draft later, the earlier checks no longer count. Check it again.
