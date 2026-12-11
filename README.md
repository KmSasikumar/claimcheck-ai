# ClaimCheck AI

**FRONTIER//26 — SPARK (Ideathon) track submission**
By Komma Sasikumar Yadav (solo) — B.Tech CSE graduate, July 2026, Vellore Institute of Technology.

## Problem
Freshers inflate resumes with skills they cannot evidence — copied skill lists, tools touched once, superlatives. Recruiters and background-verification (BGV) checks catch this late: after interviews, sometimes after offers. The candidate loses the job; the company loses weeks. Existing ATS tools check keyword *presence* — they reward stuffing. Nobody checks keyword *evidence*.

## Idea
ClaimCheck AI checks every skill claimed on a resume against evidence inside the same resume (projects, internships, shipped work, users, metrics). Each claim is labelled **Supported** (with the exact evidence line quoted) or **Unsupported** (listed but never demonstrated). It also flags inflation language ("expert", "10 years", absolutes, generic filler) and, given a job description, shows matched vs missing JD skills.

Output: a **Claim Trust Score** (supported ÷ claimed) and a **JD Fit Score**, with a fix list: add evidence, or remove the claim.

## Working prototype (evidence for feasibility)
This repo contains a working prototype of the core engine:
- `index.html` — paste resume + optional JD, get scores, supported/unsupported claims with quoted evidence, missing JD skills, inflation flags.
- `analyser.js` — pure, dependency-free analysis logic (skill lexicon, evidence-line detection, inflation rules).
- `test.mjs` — 11 automated tests, all passing (`node test.mjs`).
- Runs 100% in the browser. No data leaves the page — important for a tool that reads personal resumes.

## How it works
1. Skill extraction against a curated lexicon (extensible; LLM extraction in the full version).
2. Evidence detection: a claim is supported only if a substantive line mentions the skill together with action/outcome words (built, deployed, users, internship…).
3. Inflation rules flag superlatives, absolute claims, experience-year claims and filler.
4. JD comparison for fit and gaps.

## Roadmap
- LLM-based claim extraction (any phrasing, not just lexicon skills) with evidence-span grounding.
- GitHub/portfolio cross-check: verify claimed projects exist and match.
- Certificate verification links; BGV-ready evidence pack export (PDF).
- Recruiter view: trust score per applicant, evidence one click away.
- Regional-language resumes (Telugu/Hindi/English) for India's fresher market.

## Impact
Honest resumes that survive BGV; fewer offer withdrawals; recruiters screen on evidence, not keywords; freshers learn to present real work well instead of inflating.

## Tools used
JavaScript (ES modules), HTML/CSS, Node.js (tests). AI assistance used for drafting and code generation, disclosed per event rules. No external APIs, no user data collected.
