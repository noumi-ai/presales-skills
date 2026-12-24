#!/usr/bin/env python3
"""Sync curated presales AI Skills from noumi.ai/resources into skills/<slug>/ while preserving
unmodified upstream SKILL.md files, supporting files, and original license/author notices."""

import argparse
import concurrent.futures
import io
import json
import os
import re
import shutil
import urllib.request
import zipfile
from collections import Counter
from datetime import datetime, timezone

UA = "Mozilla/5.0 (compatible; NoumiSkillsSync/2.0; +https://noumi.ai/resources)"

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


def fetch_bytes(url, retries=3):
    last_err = None
    for _ in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except Exception as e:
            last_err = e
    raise last_err


def fetch_text(url, retries=3):
    return fetch_bytes(url, retries=retries).decode("utf-8", errors="replace")


def extract_author_and_license(node):
    author = ""
    raw_author = node.get("author")
    if isinstance(raw_author, dict):
        author = (raw_author.get("name") or "").strip()
    elif isinstance(raw_author, list) and raw_author:
        first = raw_author[0]
        author = (first.get("name") if isinstance(first, dict) else str(first)).strip()
    elif isinstance(raw_author, str):
        author = raw_author.strip()

    lic = ""
    raw_lic = node.get("license")
    if isinstance(raw_lic, dict):
        lic = (raw_lic.get("name") or raw_lic.get("url") or "").strip()
    elif isinstance(raw_lic, str):
        lic = raw_lic.strip()
    return author, lic


def parse_detail(url):
    slug = url.rstrip("/").split("/")[-1]
    html = fetch_text(url)
    ld_blocks = re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)
    stage_name, stage_slug, title, short_desc, meta_desc = "General", "general", "", "", ""
    author, license_name = "", ""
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
                a, l = extract_author_and_license(node)
                if a:
                    author = a
                if l:
                    license_name = l
            elif t == "WebPage":
                if not title:
                    title = node.get("name") or ""
                meta_desc = node.get("description") or meta_desc

    prefix = f"/assets/free-library/{slug}/"
    own_assets = sorted(set(re.findall(re.escape(prefix) + r'[^"\'>\s\\]+', html)))
    skill_md_url = next(("https://noumi.ai" + a for a in own_assets if a.endswith("/SKILL.md")), None)
    zip_url = (
        next(("https://noumi.ai" + a for a in own_assets if a == f"{prefix}{slug}.zip"), None)
        or next(("https://noumi.ai" + a for a in own_assets if a.endswith(".zip") and "/example" not in a), None)
        or next(("https://noumi.ai" + a for a in own_assets if a.endswith(".zip")), None)
    )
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
        "author": author,
        "license": license_name,
        "skill_md_url": skill_md_url,
        "zip_url": zip_url,
        "cover_url": cover_url,
    }


def parse_license_notice(notice_text):
    info = {}
    for key, pat in [
        ("publisher", r"^Publisher:\s*(.+)$"),
        ("license", r"^Licen[cs]e:\s*(.+)$"),
        ("upstream_source", r"^Source:\s*(.+)$"),
    ]:
        m = re.search(pat, notice_text, re.M | re.I)
        if m:
            info[key] = m.group(1).strip()
    return info


def md_escape(s):
    return re.sub(r"\s+", " ", (s or "").replace("|", "\\|")).strip()


def safe_rel_path(rel_path):
    norm = os.path.normpath(rel_path).replace("\\", "/")
    if norm.startswith("/") or norm.startswith("../") or "/../" in norm or norm == "..":
        return None
    return norm


def build_repo(repo_root, catalog):
    skills_items = [x for x in catalog if x.get("skill_md_url")]
    print(f"Downloading {len(skills_items)} official skill ZIP bundles from noumi.ai...")

    def fetch_bundle(item):
        if item.get("zip_url"):
            zbytes = fetch_bytes(item["zip_url"])
            return item, zbytes, None
        raw = fetch_bytes(item["skill_md_url"])
        return item, None, raw

    fetched = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = [ex.submit(fetch_bundle, it) for it in skills_items]
        for f in concurrent.futures.as_completed(futs):
            fetched.append(f.result())

    skills_dir = os.path.join(repo_root, "skills")
    if os.path.exists(skills_dir):
        shutil.rmtree(skills_dir)
    os.makedirs(skills_dir, exist_ok=True)

    manifest = []
    fetched.sort(key=lambda tup: (tup[0]["stage_slug"], tup[0]["slug"]))

    for item, zbytes, raw_md_bytes in fetched:
        slug = item["slug"]
        sdir = os.path.join(skills_dir, slug)
        os.makedirs(sdir, exist_ok=True)

        extracted_files = []
        notice_info = {}
        has_notice = False

        if zbytes is not None:
            with zipfile.ZipFile(io.BytesIO(zbytes)) as zf:
                for member in zf.infolist():
                    if member.is_dir():
                        continue
                    name = member.filename.lstrip("./")
                    # Preserve full unmodified skill/ subtree + LICENSE_NOTICE.txt at skill folder root
                    if name.startswith("skill/"):
                        rel = safe_rel_path(name[len("skill/"):])
                        if not rel or "__MACOSX" in rel or os.path.basename(rel).startswith("._"):
                            continue
                        dest = os.path.join(sdir, rel)
                        os.makedirs(os.path.dirname(dest), exist_ok=True)
                        with open(dest, "wb") as out_f:
                            out_f.write(zf.read(member))
                        extracted_files.append(rel)
                    elif os.path.basename(name).upper() == "LICENSE_NOTICE.TXT":
                        raw_notice = zf.read(member)
                        with open(os.path.join(sdir, "LICENSE_NOTICE.txt"), "wb") as out_f:
                            out_f.write(raw_notice)
                        has_notice = True
                        notice_info = parse_license_notice(raw_notice.decode("utf-8", errors="replace"))
                        extracted_files.append("LICENSE_NOTICE.txt")
        elif raw_md_bytes is not None:
            with open(os.path.join(sdir, "SKILL.md"), "wb") as out_f:
                out_f.write(raw_md_bytes)
            extracted_files.append("SKILL.md")

        if not os.path.exists(os.path.join(sdir, "SKILL.md")):
            raise RuntimeError(f"Missing SKILL.md after extraction for {slug}")

        author = notice_info.get("publisher") or item.get("author") or "Original upstream author"
        license_name = notice_info.get("license") or item.get("license") or "See LICENSE_NOTICE.txt"
        upstream_source = notice_info.get("upstream_source") or ""

        if not has_notice:
            notice_fallback = (
                f"Title: {item['title']}\n"
                f"Publisher: {author}\n"
                f"License: {license_name}\n"
                f"Preview: https://noumi.ai/resources/{slug}\n"
            )
            with open(os.path.join(sdir, "LICENSE_NOTICE.txt"), "w", encoding="utf-8") as out_f:
                out_f.write(notice_fallback)
            extracted_files.append("LICENSE_NOTICE.txt")

        manifest.append({
            "name": slug,
            "slug": slug,
            "title": item["title"],
            "description": item["description"],
            "stage_slug": item["stage_slug"],
            "stage_name": item["stage_name"],
            "author": author,
            "license": license_name,
            "upstream_source": upstream_source,
            "files_count": len(extracted_files),
            "path": f"skills/{slug}/SKILL.md",
            "notice_path": f"skills/{slug}/LICENSE_NOTICE.txt",
            "url": f"https://noumi.ai/resources/{slug}?utm_source=github-skills",
            "cover_url": item.get("cover_url"),
        })

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    # Write manifest.json
    with open(os.path.join(repo_root, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "count": len(manifest),
                "source": "https://noumi.ai/resources/ai-skills",
                "license_note": "Repository glue, sync scripts, README, and catalog metadata are MIT-licensed by Noumi. Each skill under skills/ is unmodified from its original upstream author and governed by its own upstream license in skills/<slug>/LICENSE_NOTICE.txt.",
                "skills": manifest,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    # Write THIRD_PARTY_NOTICES.md
    lic_counts = Counter(m["license"] for m in manifest)
    pub_counts = Counter(m["author"] for m in manifest)
    notice_lines = [
        f"# Third-Party Notices & Upstream Attribution ({len(manifest)} Curated Skills)",
        "",
        "Every skill under `skills/<slug>/` in this repository is curated and redistributed **unmodified** from its original open-source author along with its `LICENSE_NOTICE.txt` and any accompanying supporting files (`references/`, `scripts/`, upstream `LICENSE*`).",
        "",
        "**Noumi does not claim authorship of or re-license these third-party skills.** The root [MIT LICENSE](LICENSE) applies **only** to Noumi's repository automation scripts, catalog metadata, and README.",
        "",
        "## License Breakdown",
        "",
        "| Upstream License | Skill Count |",
        "| :--- | :---: |",
    ]
    for lic_name, cnt in lic_counts.most_common():
        notice_lines.append(f"| `{lic_name}` | {cnt} |")
    notice_lines += [
        "",
        "## Complete Attribution Table",
        "",
        "| Skill | Upstream Publisher / Author | Upstream License | Upstream Source | Local Notice |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for m in sorted(manifest, key=lambda x: x["slug"]):
        src_cell = f"[Upstream]({m['upstream_source']})" if m["upstream_source"] else "See notice"
        notice_lines.append(
            f"| [`{m['slug']}`]({m['path']}) | {md_escape(m['author'])} | `{md_escape(m['license'])}` | {src_cell} | [LICENSE_NOTICE.txt]({m['notice_path']}) |"
        )
    notice_lines.append("")
    with open(os.path.join(repo_root, "THIRD_PARTY_NOTICES.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(notice_lines))

    # Group by stage for README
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
            "| Skill | Author & License | What It Produces | Worked Example |",
            "| :--- | :--- | :--- | :--- |",
        ]
        for r in rows:
            short = md_escape(r["description"])
            if len(short) > 125:
                short = short[:122].rstrip() + "..."
            lines.append(
                f"| **[`{r['slug']}`]({r['path']})** | {md_escape(r['author'])} · `{md_escape(r['license'])}` | {short} | [Preview →]({r['url']}) |"
            )
        lines.append("")
        stage_sections.append("\n".join(lines))

    top_publishers = ", ".join(f"{pub} ({cnt})" for pub, cnt in pub_counts.most_common(6))
    readme = f"""<p align="center">
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills&utm_medium=banner">
    <img src="assets/banner-presales-skills.png" alt="Noumi Curated Presales AI Agent Skills — 76 Open-Source SKILL.md Workflows" width="100%" />
  </a>
</p>

<p align="center">
  <a href="#what-this-repository-is"><strong>Overview</strong></a> ·
  <a href="#presales-scenarios--pain-points-solved"><strong>Pain Points Solved</strong></a> ·
  <a href="#browse-by-presales-deal-stage"><strong>Deal Stages</strong></a> ·
  <a href="#full-skills-directory-{len(manifest)}-curated-skills"><strong>All {len(manifest)} Skills</strong></a> ·
  <a href="THIRD_PARTY_NOTICES.md"><strong>Attribution &amp; Licenses</strong></a> ·
  <a href="https://github.com/noumi-ai/presales-resources"><strong>165 Templates &amp; Resources</strong></a> ·
  <a href="https://github.com/noumi-ai/project-memes"><strong>Project Memes</strong></a>
</p>

# Curated Presales AI Agent Skills ({len(manifest)} Open-Source `SKILL.md` Workflows)

## What This Repository Is

**`noumi-ai/presales-skills`** is a curated open-source mirror of **{len(manifest)} AI Agent Skills (`SKILL.md`)** selected and organized across all **10 B2B presales deal stages**, synced daily from the open-access [Noumi Free Presales Library](https://noumi.ai/resources/ai-skills?utm_source=github-skills).

Each skill folder preserves the **unmodified upstream `SKILL.md`**, all supporting `references/` or `scripts/` files, and the upstream **`LICENSE_NOTICE.txt`** from its original open-source publisher (including {top_publishers}, and more). On [noumi.ai/resources/ai-skills](https://noumi.ai/resources/ai-skills?utm_source=github-skills), each skill is paired with visual page previews and independently authored worked DOCX/XLSX/Draw.io examples with zero sign-up required.

> **Attribution & Licensing Transparency:** Noumi curates and organizes these skills for presales practitioners—Noumi does **not** claim authorship of or re-license third-party skills. Every skill remains governed by its original upstream license (`Apache-2.0`, `MIT`, `ISC`, `MIT-0`, etc.). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and each folder's `LICENSE_NOTICE.txt` for full provenance.

---

## Who This Is Useful For

- **Sales Engineers (SEs) & Solution Consultants (SCs)** preparing discovery briefs, tailored customer demos, PoC success plans, and technical RFP responses.
- **Solutions Architects (SAs)** building AWS/Azure/GCP diagrams, Draw.io/Mermaid topologies, threat models, and TCO comparisons.
- **Proposal Managers & Bid Teams** extracting compliance matrices, mapping security evidence, and reviewing DPAs or SOW redlines.
- **Technical Founders & Forward-Deployed Engineers (FDEs)** running complex enterprise deals without a large dedicated bid desk.

---

## Presales Scenarios & Pain Points Solved

| Real-World SE Pain Point | Presales Scenario | Curated Skills Included |
| :--- | :--- | :--- |
| **Manual RFP parsing eats 8+ hours per bid** and misses subtle mandatory or compliance exceptions | RFP &amp; Security Questionnaires | [`rfp-compliance-matrix-excel-skill`](skills/rfp-compliance-matrix-excel-skill/SKILL.md), [`rfp-evidence-planning-and-response-drafting-skill`](skills/rfp-evidence-planning-and-response-drafting-skill/SKILL.md), [`enterprise-compliance-evidence-mapping-skill`](skills/enterprise-compliance-evidence-mapping-skill/SKILL.md) |
| **Redrawing clean architecture diagrams** before every technical design review is slow and inconsistent | Technical Architecture &amp; Reviews | [`aws-architecture-diagrams-in-draw-io`](skills/aws-architecture-diagrams-in-draw-io/SKILL.md), [`auto-routed-architecture-diagrams-in-draw-io`](skills/auto-routed-architecture-diagrams-in-draw-io/SKILL.md), [`azure-resource-topology-and-mermaid-diagrams`](skills/azure-resource-topology-and-mermaid-diagrams/SKILL.md), [`architecture-threat-model-and-data-flow-review`](skills/architecture-threat-model-and-data-flow-review/SKILL.md) |
| **Walking into discovery calls under-prepared** with scattered CRM notes and no stakeholder map | Pre-Call Research &amp; Qualification | [`account-research-brief-for-a-first-sales-call`](skills/account-research-brief-for-a-first-sales-call/SKILL.md), [`discovery-call-preparation-brief`](skills/discovery-call-preparation-brief/SKILL.md), [`buying-committee-stakeholder-mapping-skill`](skills/buying-committee-stakeholder-mapping-skill/SKILL.md) |
| **Generic demos and unquantified ROI** stall deals when procurement or the CFO steps in | Demo Prototypes &amp; Business Cases | [`clickable-customer-discovery-prototype-skill`](skills/clickable-customer-discovery-prototype-skill/SKILL.md), [`executive-business-case-presentation-skill`](skills/executive-business-case-presentation-skill/SKILL.md), [`azure-architecture-cost-and-tco-estimation-skill`](skills/azure-architecture-cost-and-tco-estimation-skill/SKILL.md) |
| **PoC scope creep &amp; late-stage SOW / DPA redlines** delay deal closure and break delivery handoff | PoC Execution, Legal &amp; Handoff | [`interactive-customer-proof-of-concept-portal`](skills/interactive-customer-proof-of-concept-portal/SKILL.md), [`dpa-review-skill`](skills/dpa-review-skill/SKILL.md), [`vendor-ai-security-review-skill`](skills/vendor-ai-security-review-skill/SKILL.md), [`word-statement-of-work-redlining-skill`](skills/word-statement-of-work-redlining-skill/SKILL.md) |
| **Battlecards go stale** and competitive objections catch reps off guard on live calls | Competitive Enablement &amp; QBRs | [`competitive-technical-profiling-and-battlecard-skill`](skills/competitive-technical-profiling-and-battlecard-skill/SKILL.md), [`technical-sales-objection-handling-skill`](skills/technical-sales-objection-handling-skill/SKILL.md), [`deal-signal-and-pipeline-risk-review-skill`](skills/deal-signal-and-pipeline-risk-review-skill/SKILL.md) |

---

## How to Use

1. **Browse locally or clone this repo**:
   ```bash
   git clone https://github.com/noumi-ai/presales-skills.git
   ```
2. **Copy any skill folder** (for example `skills/rfp-compliance-matrix-excel-skill/`) into your AI agent's local skills directory (e.g., Claude Code, Cursor, Codex, or Gemini CLI). Keep its `references/` and `LICENSE_NOTICE.txt` alongside `SKILL.md`.
3. **Inspect visual previews & worked examples** with zero sign-up at [noumi.ai/resources/ai-skills](https://noumi.ai/resources/ai-skills?utm_source=github-skills), or pair these with our companion 165-asset index in [`noumi-ai/presales-resources`](https://github.com/noumi-ai/presales-resources) (including 53 Noumi-authored editable Excel, Word, PowerPoint, and Draw.io templates).

---

## Browse by Presales Deal Stage

| Deal Stage | Skills | Web Previews &amp; Worked Examples |
| :--- | :---: | :--- |
{chr(10).join(stage_nav_rows)}

---

## Full Skills Directory ({len(manifest)} Curated Skills)

{chr(10).join(stage_sections)}

---

## Licensing & Attribution

- **Curated Skills (`skills/*`)**: Each skill is redistributed unmodified under its original upstream open-source license (`Apache-2.0`, `MIT`, `ISC`, `MIT-0`, etc.). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and each skill's `LICENSE_NOTICE.txt`.
- **Repository Tooling & Index (`scripts/`, `README.md`, `manifest.json`)**: Licensed by Noumi under [MIT](LICENSE).
- **Need full multi-file enterprise deal workflows?** Local single-file skills work well for standalone tasks. When a live enterprise pursuit spans a 200-page RFP, addendum revisions, call transcripts, and multi-file proposals that require quote-level source traceability and editable Word/Excel/PowerPoint outputs inside an isolated workspace, explore [Noumi](https://noumi.ai?utm_source=github-skills).

---

*Auto-synced daily from [`noumi.ai/resources/ai-skills`](https://noumi.ai/resources/ai-skills?utm_source=github-skills) (last synced: `{today}`) · Curated open-source skills retain their [original upstream licenses](THIRD_PARTY_NOTICES.md).*
"""
    with open(os.path.join(repo_root, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)

    print(f"Generated {len(manifest)} unmodified skills + THIRD_PARTY_NOTICES.md + manifest.json + README.md in {repo_root}")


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
