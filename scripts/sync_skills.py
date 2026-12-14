#!/usr/bin/env python3
"""Sync all presales AI Skills from noumi.ai/resources into skills/<name>/SKILL.md and regenerate README.md."""

import argparse
import concurrent.futures
import json
import os
import re
import shutil
import urllib.request
from datetime import datetime, timezone

UA = "Mozilla/5.0 (compatible; NoumiSkillsSync/1.0; +https://noumi.ai/resources)"

STAGE_ORDER = [
    ("discovery-qualification", "Discovery & qualification"),
    ("demo-storytelling", "Demo & prototypes"),
    ("poc-pov", "PoC & mutual plans"),
    ("architecture-diagrams", "Architecture & diagrams"),
    ("integration-api-migration", "Integration & migration"),
    ("rfp-security-compliance", "RFP, security & compliance"),
    ("business-case-roi", "Business case & ROI"),
    ("proposal-sow-handoff", "Proposal, SOW & handoff"),
    ("competitive-battlecards", "Competitive intelligence"),
    ("presales-ops-qbr", "Presales ops & QBR"),
]

NON_DETAIL_SLUGS = {"templates", "ai-skills"} | {s for s, _ in STAGE_ORDER}


def fetch_text(url, retries=3):
    last_err = None
    for _ in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception as e:
            last_err = e
    raise last_err


def parse_detail(url):
    slug = url.rstrip("/").split("/")[-1]
    html = fetch_text(url)
    ld_blocks = re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)
    stage_name, stage_slug, title, short_desc, meta_desc = "General", "general", "", "", ""
    for blk in ld_blocks:
        try:
            data = json.loads(blk)
        except Exception:
            continue
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        for node in nodes:
            t = node.get("@type")
            if t == "BreadcrumbList":
                elems = node.get("itemListElement", [])
                if len(elems) >= 2:
                    stage_name = elems[1].get("name", stage_name)
                    iu = elems[1].get("item", "")
                    if "/resources/" in iu:
                        stage_slug = iu.rstrip("/").split("/")[-1]
            elif t == "SoftwareSourceCode":
                title = node.get("name") or title
                short_desc = node.get("description") or short_desc
            elif t == "WebPage":
                if not title:
                    title = node.get("name") or ""
                meta_desc = node.get("description") or meta_desc

    prefix = f"/assets/free-library/{slug}/"
    own_assets = sorted(set(re.findall(re.escape(prefix) + r'[^"\'>\s\\]+', html)))
    skill_md_url = next(("https://noumi.ai" + a for a in own_assets if a.endswith("/SKILL.md")), None)
    cover_url = (
        next(("https://noumi.ai" + a for a in own_assets if a.endswith("cover-800.webp")), None)
        or next(("https://noumi.ai" + a for a in own_assets if a.endswith("cover.webp")), None)
    )
    return {
        "slug": slug,
        "url": url,
        "title": title.strip() or slug.replace("-", " ").title(),
        "description": (short_desc or meta_desc).strip(),
        "stage_slug": stage_slug,
        "stage_name": stage_name,
        "skill_md_url": skill_md_url,
        "cover_url": cover_url,
    }


def make_skill_id(slug):
    clean = re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-")
    clean = re.sub(r"-{2,}", "-", clean)
    # Remove restricted terms if any (skills.sh spec)
    clean = clean.replace("claude", "ai").replace("anthropic", "ai")
    if len(clean) <= 64:
        return clean
    parts = clean.split("-")
    out = []
    for p in parts:
        cand = "-".join(out + [p])
        if len(cand) <= 64:
            out.append(p)
        else:
            break
    return "-".join(out) or clean[:64].rstrip("-")


def extract_frontmatter_and_body(raw_md):
    text = raw_md.lstrip("\ufeff").strip()
    fm = {}
    body = text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if m:
        fm_raw, body = m.group(1), m.group(2).strip()
        # Simple key extractor for name & description (handles single or multi-line descriptions)
        dm = re.search(r'^description:\s*(.+?)(?=\n[a-zA-Z0-9_-]+:|\Z)', fm_raw, re.M | re.S)
        if dm:
            desc_val = dm.group(1).strip()
            desc_val = re.sub(r"^[>|]-?\s*\n?", "", desc_val)
            desc_val = re.sub(r"\s+", " ", desc_val).strip().strip('"').strip("'")
            fm["description"] = desc_val
        nm = re.search(r'^name:\s*(.+)$', fm_raw, re.M)
        if nm:
            fm["name"] = nm.group(1).strip().strip('"').strip("'")
    return fm, body


def yaml_quote(s):
    s = re.sub(r"\s+", " ", s or "").strip()
    if len(s) > 980:
        s = s[:977].rstrip() + "..."
    s = s.replace('\\"', '"').replace("\\", "").replace('"', '\\"')
    return f'"{s}"'


def md_escape(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", "\\|")).strip()


def build_repo(repo_root, catalog):
    skills_items = [x for x in catalog if x.get("skill_md_url")]
    print(f"Downloading {len(skills_items)} live SKILL.md files...")

    def fetch_skill(item):
        raw = fetch_text(item["skill_md_url"])
        return item, raw

    fetched = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(fetch_skill, it) for it in skills_items]
        for f in concurrent.futures.as_completed(futs):
            fetched.append(f.result())

    skills_dir = os.path.join(repo_root, "skills")
    if os.path.exists(skills_dir):
        shutil.rmtree(skills_dir)
    os.makedirs(skills_dir, exist_ok=True)

    used_ids = set()
    manifest = []
    fetched.sort(key=lambda pair: (pair[0]["stage_slug"], pair[0]["slug"]))

    for item, raw_md in fetched:
        sid = make_skill_id(item["slug"])
        base = sid
        n = 2
        while sid in used_ids:
            sid = f"{base[:60]}-{n}"
            n += 1
        used_ids.add(sid)

        fm, body = extract_frontmatter_and_body(raw_md)
        desc = fm.get("description") or item["description"] or item["title"]
        page_url = f"https://noumi.ai/resources/{item['slug']}?utm_source=github-skill"

        # Strip any prior footer if re-synced
        body = re.sub(r"\n+---\n+\*Interactive preview, downloadable worked example.*?\*\s*$", "", body, flags=re.S).strip()

        normalized = (
            "---\n"
            f"name: {sid}\n"
            f"description: {yaml_quote(desc)}\n"
            "license: MIT\n"
            "metadata:\n"
            "  author: noumi-ai\n"
            f"  stage: {item['stage_slug']}\n"
            f"  source: {page_url}\n"
            "---\n\n"
            f"{body}\n\n"
            "---\n"
            f"*Interactive preview, downloadable worked example, and free web workspace: [View on Noumi Free Presales Library]({page_url})*\n"
        )

        sdir = os.path.join(skills_dir, sid)
        os.makedirs(sdir, exist_ok=True)
        with open(os.path.join(sdir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(normalized)

        manifest.append({
            "name": sid,
            "slug": item["slug"],
            "title": item["title"],
            "description": item["description"],
            "stage_slug": item["stage_slug"],
            "stage_name": item["stage_name"],
            "path": f"skills/{sid}/SKILL.md",
            "url": f"https://noumi.ai/resources/{item['slug']}?utm_source=github-skills",
            "cover_url": item.get("cover_url"),
        })

    # Write manifest.json
    with open(os.path.join(repo_root, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "count": len(manifest),
                "source": "https://noumi.ai/resources/ai-skills",
                "skills": manifest,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    # Group by stage
    by_stage = {}
    for m in manifest:
        by_stage.setdefault(m["stage_slug"], []).append(m)

    stage_nav_rows = []
    stage_sections = []
    for st_slug, st_label in STAGE_ORDER:
        rows = by_stage.get(st_slug, [])
        if not rows:
            continue
        anchor = re.sub(r"[^a-z0-9]+", "-", st_label.lower()).strip("-")
        stage_nav_rows.append(
            f"| [{st_label}](#{anchor}) | **{len(rows)}** | [Browse on noumi.ai →](https://noumi.ai/resources/{st_slug}?utm_source=github-skills) |"
        )
        lines = [
            f"### {st_label}",
            "",
            f"> Full interactive previews & downloadable worked examples: [noumi.ai/resources/{st_slug}](https://noumi.ai/resources/{st_slug}?utm_source=github-skills)",
            "",
            "| Skill | What It Produces | Install / Web Preview |",
            "| :--- | :--- | :--- |",
        ]
        for r in rows:
            short = md_escape(r["description"])
            if len(short) > 135:
                short = short[:132].rstrip() + "..."
            lines.append(
                f"| **[`{r['name']}`]({r['path']})** | {short} | [Worked Example →]({r['url']}) |"
            )
        lines.append("")
        stage_sections.append("\n".join(lines))

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    readme = f"""<p align="center">
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills&utm_medium=banner">
    <img src="assets/banner-presales-skills.png" alt="Noumi Presales AI Agent Skills — 76 SKILL.md Workflows" width="100%" />
  </a>
</p>

<p align="center">
  <a href="#what-this-repository-is"><strong>Overview</strong></a> ·
  <a href="#presales-scenarios--pain-points-solved"><strong>Pain Points Solved</strong></a> ·
  <a href="#quick-install"><strong>Quick Install</strong></a> ·
  <a href="#full-skills-directory-{len(manifest)}-skills"><strong>All {len(manifest)} Skills</strong></a> ·
  <a href="https://github.com/noumi-ai/presales-resources"><strong>165 Templates &amp; Resources</strong></a> ·
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills"><strong>Web Previews</strong></a>
</p>

# Presales AI Agent Skills ({len(manifest)} Production `SKILL.md` Workflows)

## What This Repository Is

**`noumi-ai/presales-skills`** is an open-source library of **{len(manifest)} structured AI Agent Skills (`SKILL.md`)** engineered specifically for B2B presales and technical sales workflows. Each skill follows the open [Agent Skills specification](https://skills.sh) so you can install it directly into **Claude Code, Cursor, Codex, OpenClaw, or Gemini CLI** and immediately turn raw deal inputs—RFPs, discovery transcripts, architecture notes, pricing sheets, and legal redlines—into client-ready presales deliverables.

All {len(manifest)} skills are MIT-licensed and synced daily from the open-access [Noumi Free Presales Library](https://noumi.ai/resources/ai-skills?utm_source=github-skills) (where you can also inspect visual page previews and download worked DOCX/XLSX/Draw.io outputs with zero sign-up).

---

## Who This Is Built For

- **Sales Engineers (SEs) & Solution Consultants (SCs)** preparing discovery briefs, tailored customer demos, PoC success plans, and technical RFP responses.
- **Solutions Architects (SAs)** building AWS/Azure/GCP diagrams, Draw.io/Mermaid topologies, threat models, and TCO comparisons.
- **Proposal Managers & Bid Teams** extracting compliance matrices, mapping security evidence, and reviewing DPAs or SOW redlines.
- **Technical Founders & Forward-Deployed Engineers (FDEs)** running complex enterprise deals without a large dedicated bid desk.

---

## Presales Scenarios & Pain Points Solved

| Real-World SE Pain Point | Presales Scenario | Ready-to-Run Skills Included |
| :--- | :--- | :--- |
| **Manual RFP parsing eats 8+ hours per bid** and misses subtle mandatory or compliance exceptions | RFP &amp; Security Questionnaires | [`rfp-compliance-matrix-excel-skill`](skills/rfp-compliance-matrix-excel-skill/SKILL.md), [`rfp-evidence-planning-and-response-drafting-skill`](skills/rfp-evidence-planning-and-response-drafting-skill/SKILL.md), [`enterprise-compliance-evidence-mapping-skill`](skills/enterprise-compliance-evidence-mapping-skill/SKILL.md) |
| **Redrawing clean architecture diagrams** before every technical design review is slow and inconsistent | Technical Architecture &amp; Reviews | [`aws-architecture-diagrams-in-draw-io`](skills/aws-architecture-diagrams-in-draw-io/SKILL.md), [`auto-routed-architecture-diagrams-in-draw-io`](skills/auto-routed-architecture-diagrams-in-draw-io/SKILL.md), [`azure-resource-topology-and-mermaid-diagrams`](skills/azure-resource-topology-and-mermaid-diagrams/SKILL.md), [`architecture-threat-model-and-data-flow-review`](skills/architecture-threat-model-and-data-flow-review/SKILL.md) |
| **Walking into discovery calls under-prepared** with scattered CRM notes and no stakeholder map | Pre-Call Research &amp; Qualification | [`account-research-brief-for-a-first-sales-call`](skills/account-research-brief-for-a-first-sales-call/SKILL.md), [`discovery-call-preparation-brief`](skills/discovery-call-preparation-brief/SKILL.md), [`buying-committee-stakeholder-mapping-skill`](skills/buying-committee-stakeholder-mapping-skill/SKILL.md) |
| **Generic demos and unquantified ROI** stall deals when procurement or the CFO steps in | Demo Prototypes &amp; Business Cases | [`clickable-customer-discovery-prototype-skill`](skills/clickable-customer-discovery-prototype-skill/SKILL.md), [`executive-business-case-presentation-skill`](skills/executive-business-case-presentation-skill/SKILL.md), [`azure-architecture-cost-and-tco-estimation-skill`](skills/azure-architecture-cost-and-tco-estimation-skill/SKILL.md) |
| **PoC scope creep &amp; late-stage SOW / DPA redlines** delay deal closure and break delivery handoff | PoC Execution, Legal &amp; Handoff | [`interactive-customer-proof-of-concept-portal`](skills/interactive-customer-proof-of-concept-portal/SKILL.md), [`dpa-review-skill`](skills/dpa-review-skill/SKILL.md), [`vendor-ai-security-review-skill`](skills/vendor-ai-security-review-skill/SKILL.md), [`word-statement-of-work-redlining-skill`](skills/word-statement-of-work-redlining-skill/SKILL.md) |
| **Battlecards go stale** and competitive objections catch reps off guard on live calls | Competitive Enablement &amp; QBRs | [`competitive-technical-profiling-and-battlecard-skill`](skills/competitive-technical-profiling-and-battlecard-skill/SKILL.md), [`technical-sales-objection-handling-skill`](skills/technical-sales-objection-handling-skill/SKILL.md), [`deal-signal-and-pipeline-risk-review-skill`](skills/deal-signal-and-pipeline-risk-review-skill/SKILL.md) |

---

## Why This Library Is One of a Kind

1. **The only open-source Agent Skills library built end-to-end for B2B presales** — most skill repositories focus on software engineering or generic marketing copy; this collection covers all **10 real presales deal stages** from first-call discovery to QBR expansion.
2. **Real operational playbooks, not one-line prompts** — every `SKILL.md` encodes domain gates, evidence-separation rules (verified facts vs. assumptions), structured output schemas, and quality checks.
3. **Paired with editable templates &amp; visual worked examples** — pair these {len(manifest)} AI skills with our companion repository [`noumi-ai/presales-resources`](https://github.com/noumi-ai/presales-resources) (87 editable Excel/Word/PPTX/Draw.io templates + 2 guides) or inspect finished outputs on [noumi.ai/resources](https://noumi.ai/resources/ai-skills?utm_source=github-skills).
4. **Zero email gate, MIT-licensed, and auto-synced daily** — inspect every instruction line in Git, fork for your own SE team, or install via CLI in 5 seconds.

---

## Quick Install

Install all **{len(manifest)} presales skills** into Claude Code, Cursor, Codex, OpenClaw, or Gemini CLI in one command:

```bash
npx skills add noumi-ai/presales-skills
```

Install a single skill (example: Excel RFP compliance matrix):

```bash
npx skills add noumi-ai/presales-skills --skill rfp-compliance-matrix-excel-skill
```

List all available skills before installing:

```bash
npx skills add noumi-ai/presales-skills --list
```

---

## Browse by Presales Deal Stage

| Deal Stage | Skills | Web Previews &amp; Worked Examples |
| :--- | :---: | :--- |
{chr(10).join(stage_nav_rows)}

---

## Full Skills Directory ({len(manifest)} Skills)

{chr(10).join(stage_sections)}

---

## Frequently Asked Questions (FAQ)

### What are the best open-source AI skills for Sales Engineers and Solution Consultants?
This repository (`noumi-ai/presales-skills`) provides {len(manifest)} MIT-licensed `SKILL.md` workflows covering all 10 B2B presales stages—including RFP compliance matrices, AWS/Azure/GCP architecture diagrams in Draw.io and Mermaid, discovery call preparation, PoC portals, TCO/ROI models, DPA/security reviews, and SOW redlining.

### How do I install these presales skills in Claude Code, Cursor, Codex, or Gemini CLI?
Run `npx skills add noumi-ai/presales-skills` to install the full collection via the open `skills.sh` CLI, or add `--skill <skill-name>` to install an individual workflow directly into your agent's local skills directory.

### Are these presales skills free to use without signing up?
Yes. Every `SKILL.md` in this repository is MIT-licensed and free to clone, modify, and share internally. Companion editable Excel, Word, PowerPoint, and Draw.io templates are also available with zero email gate in [`noumi-ai/presales-resources`](https://github.com/noumi-ai/presales-resources) and at [noumi.ai/resources](https://noumi.ai/resources/ai-skills?utm_source=github-skills).

### When should I use local Agent Skills vs. a dedicated presales workspace like Noumi?
Local Agent Skills work best for fast, single-task runs on individual files inside your coding/CLI agent. When a live enterprise deal spans a 200-page RFP, shifting addendum emails, call recordings, and multi-file proposals that require quote-level source traceability and editable team outputs inside an encrypted, isolated workspace, you can run the full deal workflow in [Noumi](https://noumi.ai?utm_source=github-skills).

---

*Auto-synced daily from [`noumi.ai/resources/ai-skills`](https://noumi.ai/resources/ai-skills?utm_source=github-skills) (last synced: `{today}`) · Licensed under [MIT](LICENSE).*
"""
    with open(os.path.join(repo_root, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)

    print(f"Generated {len(manifest)} skills + manifest.json + README.md in {repo_root}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-cache", help="Path to cached catalog.json")
    ap.add_argument("--repo-root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    args = ap.parse_args()

    if args.from_cache and os.path.exists(args.from_cache):
        catalog = json.load(open(args.from_cache, encoding="utf-8"))
    else:
        sm = fetch_text("https://noumi.ai/sitemap.xml")
        urls = sorted(set(u for u in re.findall(r"<loc>(.*?)</loc>", sm) if "/resources/" in u))
        detail_urls = [u for u in urls if u.rstrip("/").split("/")[-1] not in NON_DETAIL_SLUGS]
        catalog = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for item in ex.map(parse_detail, detail_urls):
                catalog.append(item)

    build_repo(args.repo_root, catalog)


if __name__ == "__main__":
    main()
