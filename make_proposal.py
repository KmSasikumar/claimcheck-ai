#!/usr/bin/env python3
"""FRONTIER//26 SPARK proposal PDF for ClaimCheck AI."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT

OUT = "/home/hatch/workspace/frontier26/ClaimCheck-AI-FRONTIER26-Proposal.pdf"
INK = HexColor("#141a30"); ACC = HexColor("#0d9488"); MUT = HexColor("#475569")

styles = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=26, leading=30, textColor=INK),
    "sub": ParagraphStyle("sub", fontName="Helvetica", fontSize=12, leading=16, textColor=ACC),
    "h": ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=INK, spaceBefore=14, spaceAfter=6),
    "b": ParagraphStyle("b", fontName="Helvetica", fontSize=11, leading=15.5, textColor=INK, alignment=TA_LEFT, spaceAfter=6),
    "m": ParagraphStyle("m", fontName="Helvetica-Oblique", fontSize=10, leading=14, textColor=MUT, spaceAfter=6),
}
P = lambda t, s="b": Paragraph(t, styles[s])

story = [
    P("ClaimCheck AI", "title"),
    P("FRONTIER//26 &mdash; SPARK (Ideathon) Track &middot; Think Beyond. Build What Matters.", "sub"),
    Spacer(1, 4*mm),
    P("Komma Sasikumar Yadav (solo) &middot; B.Tech CSE graduate, July 2026, Vellore Institute of Technology &middot; kommamani012@gmail.com", "m"),
    P("The problem", "h"),
    P("Freshers inflate resumes with skills they cannot evidence: copied skill lists, tools touched once, superlatives. "
      "Recruiters and background-verification (BGV) checks catch this <b>late</b> &mdash; after interviews, sometimes after offers. "
      "The candidate loses the job; the company loses weeks of hiring effort. Existing ATS tools check keyword <b>presence</b>, "
      "which rewards stuffing. Nobody checks keyword <b>evidence</b>."),
    P("Who is affected: millions of first-job seekers (India alone produces over a million engineering graduates a year), "
      "campus placement cells, and every employer running BGV on fresher hires.", "m"),
    P("The idea", "h"),
    P("ClaimCheck AI checks every skill claimed on a resume against evidence inside the same resume &mdash; projects, "
      "internships, shipped work, users, metrics. Each claim is labelled <b>Supported</b> (with the exact evidence line quoted) "
      "or <b>Unsupported</b> (listed, but never demonstrated). It flags inflation language (&ldquo;expert&rdquo;, absolute claims, "
      "experience-year claims, generic filler) and, given a job description, shows matched vs missing JD skills."),
    P("The output is a <b>Claim Trust Score</b> (supported &divide; claimed), a <b>JD Fit Score</b>, and a concrete fix list: "
      "<i>add evidence, or remove the claim.</i>"),
    P("Originality", "h"),
    P("ATS tools optimise for passing filters; resume builders optimise for looks. ClaimCheck optimises for <b>truth that "
      "survives verification</b> &mdash; evidence-grounding applied to the candidate&rsquo;s own document, before submission. "
      "The evidence quote for every supported claim makes the judgement auditable, not a black-box score."),
    P("Feasibility &mdash; working prototype already built", "h"),
    P("A working prototype of the core engine accompanies this proposal (GitHub repo linked in the Devpost submission): "
      "paste a resume and an optional JD; get trust/fit scores, supported and unsupported claims with quoted evidence, "
      "missing JD skills and inflation flags. Pure JavaScript, zero dependencies, 11 automated tests passing, and it runs "
      "100% in the browser &mdash; no resume data ever leaves the page, which matters for a tool reading personal documents."),
    P("How it works", "h"),
    P("1. <b>Skill extraction</b> against a curated lexicon (LLM extraction in the full version).<br/>"
      "2. <b>Evidence detection</b>: a claim counts as supported only if a substantive line mentions the skill with "
      "action/outcome words (built, deployed, users, internship&hellip;).<br/>"
      "3. <b>Inflation rules</b> flag superlatives, absolutes, year claims and filler.<br/>"
      "4. <b>JD comparison</b> for fit score and skill gaps."),
    P("Roadmap", "h"),
    P("&bull; LLM claim extraction with evidence-span grounding (any phrasing, not just lexicon skills)<br/>"
      "&bull; GitHub/portfolio cross-check: claimed projects verified to exist<br/>"
      "&bull; Certificate verification links; BGV-ready evidence-pack PDF export<br/>"
      "&bull; Recruiter view: trust score per applicant, evidence one click away<br/>"
      "&bull; Telugu/Hindi/English resumes for India&rsquo;s fresher market"),
    P("Impact", "h"),
    P("Honest resumes that survive BGV. Fewer withdrawn offers. Recruiters screening on evidence instead of keywords. "
      "And freshers learning to present real work well &mdash; instead of inflating and being caught."),
    P("Tools &amp; disclosure", "h"),
    P("JavaScript (ES modules), HTML/CSS, Node.js for tests. AI assistance was used for drafting and code generation, "
      "disclosed per FRONTIER//26 rules. No external APIs; no user data collected; solo entry, original work."),
]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm,
                        title="ClaimCheck AI — FRONTIER//26 SPARK Proposal", author="Komma Sasikumar Yadav")
doc.build(story)
print("WROTE", OUT)
