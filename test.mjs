import { analyse, findSkills } from "./analyser.js";
let pass = 0, fail = 0;
const check = (name, cond) => { cond ? pass++ : fail++; console.log((cond ? "PASS" : "FAIL"), name); };

const resume = `Skills: Python, React, Docker, Kubernetes
Built a task management app with React and Node.js used by 100+ users, deployed live.
Developed REST API integrations in Python during my internship.`;
const jd = "We need Python, React, SQL and AWS experience.";

const r = analyse(resume, jd);
check("finds resume skills", r.resumeSkills.includes("python") && r.resumeSkills.includes("react"));
check("react supported by evidence", r.supported.some(s => s.skill === "react"));
check("docker unsupported (listed, no evidence)", r.unsupported.some(s => s.skill === "docker"));
check("kubernetes unsupported", r.unsupported.some(s => s.skill === "kubernetes"));
check("missing JD skills sql+aws", r.missing.includes("sql") && r.missing.includes("aws"));
check("matched python+react", r.matched.includes("python") && r.matched.includes("react"));
check("trust score between 0-100", r.trustScore >= 0 && r.trustScore <= 100);
check("fit score 50", r.fitScore === 50);
check("empty JD fit null", analyse(resume, "").fitScore === null);
check("inflation flag", analyse("Expert guru with 10 years experience", "").flags.length >= 2);
check("findSkills basic", findSkills("I know Python and SQL").length === 2);
console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
