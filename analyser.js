// ClaimCheck AI — resume claim-vs-evidence checker (pure logic, no network).
const SKILLS = [
  "python","javascript","typescript","java","sql","c++","react","react native","next.js",
  "node.js","django","fastapi","express","mongodb","firebase","tensorflow","opencv",
  "machine learning","deep learning","nlp","rest api","git","docker","kubernetes","aws",
  "azure","html","css","tailwind","postgresql","mysql","redis","graphql","flutter",
  "kotlin","swift","php","laravel","angular","vue","spring boot","data analysis","excel",
  "power bi","tableau","figma","ui/ux","testing","selenium","linux","c","r","go","rust"
];
const EVIDENCE_WORDS = ["built","developed","implemented","designed","deployed","shipped","created",
  "led","integrated","automated","optimised","optimized","reduced","improved","users","project",
  "intern","internship","github","live","production","api","dashboard","app","system","platform"];
const INFLATION = [
  { re: /\b(expert|guru|ninja|world[- ]class|best)\b/i, label: "Unverifiable superlative" },
  { re: /\b\d+\s*\+?\s*(years?|yrs?)\b/i, label: "Years-of-experience claim — check it matches dates" },
  { re: /\b(100%|fully|completely)\b/i, label: "Absolute claim" },
  { re: /\b(passionate|hardworking|team player|quick learner)\b/i, label: "Generic filler without evidence" }
];

export function findSkills(text) {
  const t = " " + text.toLowerCase().replace(/[^a-z0-9+#./ ]/g, " ") + " ";
  return SKILLS.filter(s => t.includes(" " + s + " ") || t.includes(" " + s + ",") || t.includes(s + " "));
}

export function evidenceFor(skill, resume) {
  const lines = resume.split(/\n|(?<=\.)\s+/).map(l => l.trim()).filter(Boolean);
  return lines.filter(l => {
    const low = l.toLowerCase();
    return low.includes(skill) && EVIDENCE_WORDS.some(w => low.includes(w)) && l.length > skill.length + 25;
  });
}

export function analyse(resume, jd) {
  const resumeSkills = findSkills(resume);
  const jdSkills = findSkills(jd || "");
  const supported = [], unsupported = [];
  for (const s of resumeSkills) {
    const ev = evidenceFor(s, resume);
    (ev.length ? supported : unsupported).push({ skill: s, evidence: ev.slice(0, 2) });
  }
  const missing = jdSkills.filter(s => !resumeSkills.includes(s));
  const matched = jdSkills.filter(s => resumeSkills.includes(s));
  const flags = [];
  for (const line of resume.split(/\n/)) {
    for (const rule of INFLATION) {
      if (rule.re.test(line) && line.trim()) flags.push({ label: rule.label, line: line.trim().slice(0, 140) });
    }
  }
  const total = resumeSkills.length || 1;
  const trustScore = Math.round((supported.length / total) * 100);
  const fitScore = jdSkills.length ? Math.round((matched.length / jdSkills.length) * 100) : null;
  return { resumeSkills, jdSkills, supported, unsupported, missing, matched, flags: flags.slice(0, 8), trustScore, fitScore };
}
