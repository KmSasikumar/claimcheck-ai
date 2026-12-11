# FRONTIER//26 Devpost submission pack — ClaimCheck AI (SPARK)

Deadline: 12 Dec 2026 17:30 IST (11 Dec AoE). Registered solo, SPARK track, Devpost account kommamani012.
Event: https://frontier26.devpost.com/ — submit via "Submit a project" / project gallery flow.

## Fields
- **Project title:** ClaimCheck AI
- **Tagline / short description:** Every resume claim, checked against evidence — supported vs unsupported skills, a Claim Trust Score, and JD fit, before a recruiter or BGV check catches inflation.
- **Track / prize category:** SPARK — International Ideathon (choose SPARK prize/track wherever the form asks)
- **Built with:** javascript, html, css, node.js
- **Try it out / demo link:** https://kmsasikumar.github.io/claimcheck-ai/
- **GitHub repo:** https://github.com/KmSasikumar/claimcheck-ai
- **Gallery image:** cover.png (in this folder; grant upload)
- **Proposal PDF (SPARK requirement):** ClaimCheck-AI-FRONTIER26-Proposal.pdf (grant upload; if the form has no file field, link the repo — PDF is committed in repo root: https://github.com/KmSasikumar/claimcheck-ai/blob/main/ClaimCheck-AI-FRONTIER26-Proposal.pdf)
- **Team:** solo — Komma Sasikumar Yadav only. Never add teammates. Never tick any "students only" declaration (graduate, July 2026, Vellore Institute of Technology; Rules page welcomes developers 13+).

## About the project (paste into description/story fields; split across Inspiration / What it does / How we built it / Challenges / Accomplishments / What's next as the form requires)

### Inspiration
Freshers inflate resumes with skills they cannot evidence — copied skill lists, tools touched once, superlatives. Recruiters and background-verification (BGV) checks catch this late: after interviews, sometimes after offers. The candidate loses the job; the company loses weeks. Existing ATS tools check keyword presence, which rewards stuffing. Nobody checks keyword evidence.

### What it does
ClaimCheck AI checks every skill claimed on a resume against evidence inside the same resume — projects, internships, shipped work, users, metrics. Each claim is labelled Supported (with the exact evidence line quoted) or Unsupported (listed but never demonstrated). It flags inflation language ("expert", absolute claims, experience-year claims, generic filler) and, given a job description, shows matched vs missing JD skills. Output: a Claim Trust Score (supported ÷ claimed), a JD Fit Score, and a concrete fix list — add evidence, or remove the claim.

### How I built it
Solo. A working prototype of the core engine accompanies this SPARK proposal: paste a resume and an optional JD and get scores, supported/unsupported claims with quoted evidence, missing JD skills and inflation flags. Pure JavaScript (ES modules), HTML/CSS, zero dependencies, 11 automated tests passing (node test.mjs), deployed on GitHub Pages. It runs 100% in the browser — no resume data ever leaves the page. AI assistance was used for drafting and code generation, disclosed per event rules.

### Challenges
Defining "evidence" without an LLM: a claim counts as supported only if a substantive line mentions the skill together with action/outcome words (built, deployed, users, internship). Balancing strictness so genuine project lines pass while bare skill lists fail — covered by the test suite.

### Accomplishments
A complete, tested, deployed prototype proving feasibility for an ideathon entry; auditable judgements (every supported claim quotes its evidence line); privacy by design (client-side only).

### What's next
LLM claim extraction with evidence-span grounding; GitHub/portfolio cross-check of claimed projects; certificate verification links; BGV-ready evidence-pack PDF export; recruiter view with trust score per applicant; Telugu/Hindi/English resumes for India's fresher market.

## Notes for the browser lane
- Sign in to Devpost with Continue with Google (saved login kommamani012@gmail.com); never ask user to click Allow when authenticated.
- If a video field is optional, skip it (SPARK requires PDF/presentation, not video). If mandatory, stop and report — do not invent.
- Verify submitted state on the project page / dashboard and screenshot it.
