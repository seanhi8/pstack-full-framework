#!/usr/bin/env python3
"""Self-contained cross-platform validation suite for the Antigravity-adapted pstack plugin."""
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(errors="backslashreplace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
failures = []


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" -- {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(name)


# 1. plugin.json schema & logo
allowed_keys = {
    "name", "displayName", "version", "description", "logo",
    "suggestedPrompts", "author", "homepage", "repository", "disabled",
}
pj = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
expect("plugin.json valid name and allowed keys",
       pj.get("name") == "pstack" and not (set(pj.keys()) - allowed_keys))
expect("plugin.json logo exists", (ROOT / pj.get("logo", "")).is_file())
expect("plugin.json has 3 suggestedPrompts", len(pj.get("suggestedPrompts", [])) == 3)

# 2. All skills have valid frontmatter; only full-engineering-framework is model-invocable
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
expect("pstack contains 61 skills", len(skills) == 61, f"found {len(skills)}")

bad_fm = []
model_invocable = []
for s in skills:
    txt = s.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", txt, re.DOTALL)
    if not m:
        bad_fm.append(s.parent.name)
        continue
    fm = m.group(1)
    nm = re.search(r"^name:\s*(\S+)", fm, re.MULTILINE)
    ds = re.search(r"^description:", fm, re.MULTILINE)
    if not nm or nm.group(1) != s.parent.name or not ds:
        bad_fm.append(s.parent.name)
    if "disable-model-invocation: true" not in fm:
        model_invocable.append(s.parent.name)

expect("all 61 skill frontmatters valid", not bad_fm, str(bad_fm))
expect("only full-engineering-framework is model-invocable",
       model_invocable == ["full-engineering-framework"], str(model_invocable))

# 3. Verify every relative link and principle-* reference in full-engineering-framework exists
fef = ROOT / "skills" / "full-engineering-framework" / "SKILL.md"
fef_txt = fef.read_text(encoding="utf-8")
broken_refs = [
    rel for rel in sorted(set(re.findall(r"\.\./[a-z0-9\-/]+\.md", fef_txt)))
    if not (fef.parent / rel).resolve().is_file()
]
expect("all relative links in full-engineering-framework exist", not broken_refs, str(broken_refs))

missing_principles = [
    pname for pname in sorted(set(re.findall(r"\bprinciple-[a-z0-9\-]+\b", fef_txt)))
    if not (ROOT / "skills" / pname / "SKILL.md").is_file()
]
expect("all referenced principle-* leaves exist", not missing_principles, str(missing_principles))
expect("full-engineering-framework maps poteto-agent and comment-sicko",
       "poteto-agent" in fef_txt and "comment-sicko" in fef_txt)

# 4. Agents adapted for Antigravity (no Cursor-only model slug or ~/.cursor search)
pa = (ROOT / "agents" / "poteto-agent.md").read_text(encoding="utf-8")
expect("poteto-agent.md has no Cursor-only slug or path",
       "claude-opus-5-5" not in pa and "~/.cursor" not in pa)
expect("comment-sicko.md exists", (ROOT / "agents" / "comment-sicko.md").is_file())

# 5. All scripts use LF line endings (safe for macOS/Linux)
crlf_scripts = [
    f.relative_to(ROOT).as_posix()
    for f in sorted(ROOT.rglob("*"))
    if f.is_file() and f.suffix.lower() in (".sh", ".py", ".ts", ".js", ".mjs")
    and b"\r\n" in f.read_bytes()
]
expect("all executable scripts use pure LF line endings", not crlf_scripts, str(crlf_scripts[:10]))

print(f"\nTOTAL_FAILURES: {len(failures)}")
sys.exit(1 if failures else 0)
