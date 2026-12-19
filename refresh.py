"""Generate a verified PR ledger and a separate issue shortlist for the run summary."""
import html
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import urlencode

START = "<!-- contributions:start -->"
END = "<!-- contributions:end -->"
REPOS = ["inngest/inngest-py", "dreamshiftdev/dreamshift", "getsentry/sentry-python",
         "mem0ai/mem0", "temporalio/sdk-python", "PostHog/posthog-python"]


def search(query, limit=100):
    params = urlencode(dict(q=query, sort="updated", order="desc", per_page=limit))
    data = json.loads(subprocess.check_output(["gh", "api", "search/issues?" + params]))
    if data.get("incomplete_results"):
        raise RuntimeError("Incomplete GitHub response")
    return data["items"]


def clean(s):
    return re.sub(r"([\\|\[\]*_\x60~])", r"\\\1", html.escape(" ".join(s.split()), quote=False))


def normalize(items):
    records = {}
    for item in items:
        link = item["html_url"]
        if not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/pull/\d+", link, re.ASCII):
            raise ValueError("Unexpected PR link")
        if item["user"]["login"].lower() != "saadtsx" or item.get("draft"):
            continue
        state = "merged" if item["pull_request"]["merged_at"] else item["state"]
        if state not in ("merged", "open", "closed"):
            raise ValueError("Unexpected state")
        records[link] = dict(url=link, title=item["title"], state=state,
                             created=item["created_at"][:10])
    if not records:
        raise RuntimeError("No records returned; keeping previous snapshot")
    return list(records.values())


def section(rows):
    lines = [START, "## Recent pull requests", "",
             "| Project | Change | Status |", "| --- | --- | --- |"]
    for row in rows[:6]:
        repo, _, number = row["url"].split("/")[-3:]
        lines.append(f'| [{clean(repo)} #{number}]({row["url"]}) | {clean(row["title"])} | {row["state"]} |')
    lines += ["", "[90-day view](https://saadtsx.github.io/#contributions) · [All public PRs](https://github.com/pulls?q=is%3Apr+author%3Asaadtsx+is%3Apublic) · [Daily checks](https://github.com/saadtsx/saadtsx/actions/workflows/field-notes.yml)", END]
    return "\n".join(lines)


def brief(rows):
    lines = ["## Daily engineering brief", "", "### Review first"]
    lines += [f'- [{clean(r["title"])}]({r["url"]})' for r in rows if r["state"] == "open"][:5]
    lines += ["", "### Candidate bugs", "Check competing patches, assignment and contribution rules before starting."]
    try:
        candidates = search("is:issue is:open no:assignee " + " ".join("repo:"+r for r in REPOS), 60)
        found = 0
        for item in candidates:
            if item["title"].lower() in {"merge queue", "dependency dashboard"}:
                continue
            if re.search(r"open a pr if|have (?:a fix|this) ready|working on (?:a |the )?(?:pr|fix)|pr ready", item.get("body") or "", re.I):
                continue
            if not re.search(r"retry|retries|duplicate|stale|timeout|reconnect|async|concurr|lost|stream|cache|latency|deadlock|race\b|queue|lease\b",item["title"],re.I):
                continue
            repo = item["repository_url"].split("/repos/")[-1]
            if repo.lower() not in {r.lower() for r in REPOS}:
                continue
            number = int(item["number"])
            if search(f'repo:{repo} is:pr is:open "{number}" in:body', 1):
                continue
            lines.append(f'- [{repo} #{number}](https://github.com/{repo}/issues/{number}) · {clean(item["title"])}')
            found += 1
            if found == 3:
                break
        if not found:
            lines.append("No qualifying candidate today. Revisit an existing review.")
    except (subprocess.CalledProcessError, RuntimeError):
        lines.append("Issue search unavailable. PR refresh unaffected.")
    lines += ["", "### Finish one small loop", "Reproduce on upstream. Write the failing test. Record the before/after result. Check for feedback before opening another PR."]
    return "\n".join(lines)


if __name__ == "__main__":
    rows = normalize(search("is:public is:pr author:saadtsx -user:saadtsx"))
    path = Path("README.md")
    before, tail = path.read_text(encoding="utf8").split(START)
    _, after = tail.split(END)
    path.write_text(before + section(rows) + after, encoding="utf8", newline="\n")
    Path("activity.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf8", newline="\n")
    report = brief(rows)
    if summary := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf8") as out:
            print(report, file=out)
    else:
        print(report)
