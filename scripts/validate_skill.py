#!/usr/bin/env python3
"""Validate an unpacked Android DesignKit skill, optionally against its template."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8")


def require(ok, problem):
    if not ok:
        raise SystemExit(problem)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(template, sync):
    manifest = ROOT / "compatibility.json"
    api = ROOT / "references/api.json"
    skill = read(ROOT / "SKILL.md")
    version = re.search(r'^  version: "([^"]+)"', skill, re.M)[1]
    target = re.search(r'^  template_version: "([^"]+)"', skill, re.M)[1]
    require(skill.startswith("---\nname: android-designkit\n"), "Unexpected skill front matter")
    if sync:
        require(template, "Specify --template before writing compatibility metadata.")
        status = subprocess.check_output(["git", "status", "--porcelain"], cwd=template)
        require(not status.strip(), "Commit template changes before syncing the skill.")
        rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=template, text=True).strip()
        data = read(template / "api/designkit.json")
        require(json.loads(data)["version"] == target, "Review the template_version in SKILL.md")
        api.write_text(data, encoding="utf-8", newline="\n")
        compatibility = dict(skill=version, template=target, commit=rev,
                             api_sha256=hashlib.sha256(data.encode()).hexdigest())
        manifest.write_text(json.dumps(compatibility, indent=2) + "\n", encoding="utf-8", newline="\n")
    record = json.loads(read(manifest))
    require(re.fullmatch("[a-f0-9]{40}", record["commit"]), "Invalid template commit")
    snapshot = json.loads(read(api))
    require(version == record["skill"], "Skill version mismatch")
    require(target == snapshot["version"] == record["template"], "Template version mismatch")
    require(record["api_sha256"] == hashlib.sha256(read(api).encode()).hexdigest(), "Modified API snapshot")
    index = read(ROOT / "references/components.md")
    for name in snapshot["catalog"].values():
        require(name in snapshot["functions"] and re.search(r"\b" + name + r"\b", index), "Missing component " + name)
    for name in re.findall(r"\bDk[A-Z]\w+", index):
        if re.search(r"\x60" + name + r"\(", index):
            require(name in snapshot["functions"] or name == "DkNavItem", "Unknown function " + name)
    for doc in [ROOT / "SKILL.md", ROOT / "README.md", *ROOT.glob("references/*.md")]:
        for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
            if link.startswith(("http://", "https://", "#")):
                continue
            path = (doc.parent / link.split("#")[0]).resolve()
            require(path.is_relative_to(ROOT) and path.is_file(), f"Broken link in {doc.name}: {link}")
    tasks = json.loads(read(ROOT / "evals/tasks.json"))
    require(all(t["prompt"] and t["checks"] for t in tasks) and len(tasks) >= 8, "Incomplete evaluation")
    if template:
        require(read(api) == read(template / "api/designkit.json"), "Template API snapshot has changed")
        for image in (ROOT / "assets").glob("*.png"):
            require(digest(image) == digest(template / "screenshots" / image.name), "Image differs: " + image.name)
        if (template / ".git").exists():
            rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=template, text=True).strip()
            if rev != record["commit"]:
                print(f"Different checkout {rev[:10]}. Verify implementation changes against the recorded commit.")
    print(f"OK: skill {version}, template {target}, {len(snapshot['catalog'])} entries, {len(tasks)} scenarios")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", type=Path)
    parser.add_argument("--sync", action="store_true")
    args = parser.parse_args()
    validate(args.template, args.sync)
