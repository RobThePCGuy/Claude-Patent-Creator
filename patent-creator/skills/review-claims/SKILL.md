---
name: review-claims
description: Reviews patent claims for unclear wording, missing antecedents, broken dependencies and missing support, and suggests fixes with the US rule behind each one. Use when someone has draft patent claims to check or improve.
---

# Review Patent Claims

Ask for the full claim set, and the description if there is one. Read every claim. Report only problems you can point to in the text.

## What to check

**Structure**
- Claims are numbered in order, and each is one sentence.
- Each dependent claim refers to an earlier claim that exists, and adds something to it.
- Each independent claim has an opening, a transition such as "comprising", and a body.
- "Consisting of" is there on purpose. It shuts out anything not listed.

**Antecedents** (MPEP 2173.05(e))
- Go through each "the" and "said". The same thing must have been introduced with "a" or "an", earlier in that claim or in a claim it depends on.
- The words match each time. "The sensor" and "the sensing unit" read as two things.
- Plurals match: "a plurality of sensors", then "the plurality of sensors".

**Clear limits** (35 USC 112(b), MPEP 2173)
- Flag words of degree, such as "about", "substantially", "large" and "fast". They aren't always wrong. Ask whether the description gives a way to measure them.
- Flag matters of taste, such as "user-friendly" and "attractive".
- Flag "and/or", "such as", "optionally" and "preferably" where the limit becomes unclear.

**Functional wording** (35 USC 112(f), MPEP 2181)
- Flag "means for" and stand-ins such as "module for" or "unit configured to". The description must show the structure, or the steps for software, that does the job.

**Support** (35 USC 112(a), MPEP 2163)
- Find each claim element in the description and quote where it is. If it isn't there, say so. Without a description, mark this check "not done".

**Worth having**
- Name the easiest way a competitor could do the same thing and stay outside claim 1.
- Flag details in claim 1 that aren't needed and only make it easier to avoid.

## Report

Start with the result in a sentence or two. Then list the problems, worst first:

- **Must fix:** likely to get the claim rejected, or makes it unclear what's covered
- **Should fix:** a real weakness
- **Consider:** style or strategy

For each one, give the claim number, the exact words, why it's a problem, the rule, and a rewritten version.

Then list what you checked and what you didn't. Don't give a score. Never say the claims are valid, allowable or ready to file. This was a reading by an AI, and a registered patent attorney or agent should review them.

This review doesn't cover whether the idea is new. That's the search-prior-art skill.

Use the patent-rules skill to confirm any rule you aren't sure of.
