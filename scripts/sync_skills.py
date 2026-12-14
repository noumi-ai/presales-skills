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
    <img src="assets/banner-presales-skills.png" alt="Noumi Presales AI Agent Skills" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills"><img src="https://img.shields.io/badge/AI_Skills-{len(manifest)}_Ready-1B4332?style=flat-square" alt="AI Skills" /></a>
  <a href="https://noumi.ai/resources?utm_source=github-skills"><img src="https://img.shields.io/badge/Presales_Stages-10_Stages-1D4ED8?style=flat-square" alt="10 Stages" /></a>
  <img src="https://img.shields.io/badge/Works_With-Claude_Code_%7C_Cursor_%7C_Codex_%7C_OpenClaw_%7C_Gemini_CLI-111827?style=flat-square" alt="Supported Agents" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-4B5563?style=flat-square" alt="MIT License" /></a>
</p>

<p align="center">
  <strong>Production-grade Agent Skills (<code>SKILL.md</code>) for Solution Engineers, Solution Consultants, and Presales Architects.</strong><br/>
  Synced automatically from the <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills">Noumi Free Presales Resource Library</a> · Need editable Excel/Word/PPTX templates too? See <a href="https://github.com/noumi-ai/presales-resources"><code>noumi-ai/presales-resources</code></a>.
</p>

---

## Quick Install

Install all **{len(manifest)} presales skills** into Claude Code, Cursor, Codex, OpenClaw, or Gemini CLI with a single command via [`skills.sh`](https://skills.sh):

```bash
npx skills add noumi-ai/presales-skills
```

Or install a single skill by name:

```bash
npx skills add noumi-ai/presales-skills --skill rfp-compliance-matrix-excel-skill
```

List all available skills before installing:

```bash
npx skills add noumi-ai/presales-skills --list
```

---

## GitHub Skills vs. Noumi Interactive Workspace

| Need | This GitHub Repo (`presales-skills`) | [Noumi Free Library & Workspace](https://noumi.ai/resources/ai-skills?utm_source=github-skills) |
| :--- | :--- | :--- |
| **Use inside Claude Code / Cursor / Codex** | Instant CLI install (`npx skills add`) | Copy `SKILL.md` or download full `.zip` with sample input & output |
| **Visual preview of real deliverables** | Markdown instructions only | High-res page previews + worked DOCX / XLSX / PPTX / Draw.io examples |
| **Multi-file deal context (200-page RFPs + calls + SOWs)** | Manual prompt & local files | Persistent deal workspace with source-grounded traceability |
| **Editable client-ready exports & data isolation** | Local markdown / manual formatting | Native editable Word/Excel/PPTX exports in an encrypted, isolated workspace |

---

## Browse by Presales Deal Stage

| Deal Stage | Skills | Web Gallery & Worked Examples |
| :--- | :---: | :--- |
{chr(10).join(stage_nav_rows)}

---

## Full Skills Directory ({len(manifest)} Skills)

{chr(10).join(stage_sections)}

---

## Contributing & Sync

- **Single Source of Truth:** Skills in this repository are automatically synced daily from [`noumi.ai/resources/ai-skills`](https://noumi.ai/resources/ai-skills?utm_source=github-skills) via GitHub Actions (last synced: `{today}`).
- **Have a presales workflow you want turned into a skill?** Open an issue or browse all **165 free presales assets** (87 editable templates + {len(manifest)} AI skills + 2 guides) at **[noumi.ai/resources](https://noumi.ai/resources?utm_source=github-skills)**.
- **License:** MIT — free to use, adapt, and share across your presales team.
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
