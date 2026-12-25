<p align="center">
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills&utm_medium=banner">
    <img src="assets/banner-presales-skills.png" alt="Noumi Curated Presales AI Agent Skills — 76 Open-Source SKILL.md Workflows" width="100%" />
  </a>
</p>

<p align="center">
  <a href="#what-this-repository-is"><strong>Overview</strong></a> ·
  <a href="#presales-scenarios--pain-points-solved"><strong>Pain Points Solved</strong></a> ·
  <a href="#browse-by-presales-deal-stage"><strong>Deal Stages</strong></a> ·
  <a href="#full-skills-directory-76-curated-skills"><strong>All 76 Skills</strong></a> ·
  <a href="THIRD_PARTY_NOTICES.md"><strong>Attribution &amp; Licenses</strong></a> ·
  <a href="https://github.com/noumi-ai/presales-resources"><strong>165 Templates &amp; Resources</strong></a> ·
  <a href="https://github.com/noumi-ai/project-memes"><strong>Project Memes</strong></a>
</p>

# Curated Presales AI Agent Skills (76 Open-Source `SKILL.md` Workflows)

## What This Repository Is

**`noumi-ai/presales-skills`** is a curated open-source mirror of **76 AI Agent Skills (`SKILL.md`)** selected and organized across all **10 B2B presales deal stages**, synced daily from the open-access [Noumi Free Presales Library](https://noumi.ai/resources/ai-skills?utm_source=github-skills).

Each skill folder preserves the **unmodified upstream `SKILL.md`**, all supporting `references/` or `scripts/` files, and the upstream **`LICENSE_NOTICE.txt`** from its original open-source publisher (including Anthropic (36), Microsoft (5), OpenAI (2), Google (2), GitHub (2), Corey Haines (2), and more). On [noumi.ai/resources/ai-skills](https://noumi.ai/resources/ai-skills?utm_source=github-skills), each skill is paired with visual page previews and independently authored worked DOCX/XLSX/Draw.io examples with zero sign-up required.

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
| [Discovery & qualification](#discovery-qualification) | **10** | [Browse on noumi.ai →](https://noumi.ai/resources/discovery-qualification?utm_source=github-skills) |
| [Demo & prototypes](#demo-prototypes) | **11** | [Browse on noumi.ai →](https://noumi.ai/resources/demo-storytelling?utm_source=github-skills) |
| [PoC & mutual plans](#poc-mutual-plans) | **6** | [Browse on noumi.ai →](https://noumi.ai/resources/poc-pov?utm_source=github-skills) |
| [Architecture & diagrams](#architecture-diagrams) | **15** | [Browse on noumi.ai →](https://noumi.ai/resources/architecture-diagrams?utm_source=github-skills) |
| [Integration & migration](#integration-migration) | **1** | [Browse on noumi.ai →](https://noumi.ai/resources/integration-api-migration?utm_source=github-skills) |
| [RFP, security & compliance](#rfp-security-compliance) | **8** | [Browse on noumi.ai →](https://noumi.ai/resources/rfp-security-compliance?utm_source=github-skills) |
| [Business case & ROI](#business-case-roi) | **6** | [Browse on noumi.ai →](https://noumi.ai/resources/business-case-roi?utm_source=github-skills) |
| [Proposal, SOW & handoff](#proposal-sow-handoff) | **5** | [Browse on noumi.ai →](https://noumi.ai/resources/proposal-sow-handoff?utm_source=github-skills) |
| [Competitive intelligence](#competitive-intelligence) | **5** | [Browse on noumi.ai →](https://noumi.ai/resources/competitive-battlecards?utm_source=github-skills) |
| [Presales ops & QBR](#presales-ops-qbr) | **9** | [Browse on noumi.ai →](https://noumi.ai/resources/presales-ops-qbr?utm_source=github-skills) |

---

## Full Skills Directory (76 Curated Skills)

### Discovery & qualification

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/discovery-qualification](https://noumi.ai/resources/discovery-qualification?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`account-research-brief-for-a-first-sales-call`](skills/account-research-brief-for-a-first-sales-call/SKILL.md)** | Anthropic · `Apache-2.0` | Presales engineers pair CRM history, public company news, and role details to draft a first-call dossier. Use the output t... | [Preview →](https://noumi.ai/resources/account-research-brief-for-a-first-sales-call?utm_source=github-skills) |
| **[`buying-committee-stakeholder-mapping-skill`](skills/buying-committee-stakeholder-mapping-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers turn discovery notes and CRM records into a graded power map workbook. Spot missing sponsors and plan... | [Preview →](https://noumi.ai/resources/buying-committee-stakeholder-mapping-skill?utm_source=github-skills) |
| **[`codebase-and-documentation-knowledge-graph`](skills/codebase-and-documentation-knowledge-graph/SKILL.md)** | Graphify Labs · `Apache-2.0` | Solutions engineers map unfamiliar repositories and product docs into an interactive HTML graph. Use the node view to chec... | [Preview →](https://noumi.ai/resources/codebase-and-documentation-knowledge-graph?utm_source=github-skills) |
| **[`deal-signal-and-pipeline-risk-review-skill`](skills/deal-signal-and-pipeline-risk-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales leaders and deal teams compare weekly CRM snapshots to surface slipping opportunities. Build a prioritized risk w... | [Preview →](https://noumi.ai/resources/deal-signal-and-pipeline-risk-review-skill?utm_source=github-skills) |
| **[`discovery-call-preparation-brief`](skills/discovery-call-preparation-brief/SKILL.md)** | Anthropic · `Apache-2.0` | Account teams combine calendar invites, CRM history, and email threads into a structured pre-call brief. Assign role-speci... | [Preview →](https://noumi.ai/resources/discovery-call-preparation-brief?utm_source=github-skills) |
| **[`discovery-call-summary-and-follow-up-skill`](skills/discovery-call-summary-and-follow-up-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers and AEs turn raw call transcripts into cited commitment lists and MEDDPICC updates. Review owners and... | [Preview →](https://noumi.ai/resources/discovery-call-summary-and-follow-up-skill?utm_source=github-skills) |
| **[`enterprise-account-and-economic-buyer-research`](skills/enterprise-account-and-economic-buyer-research/SKILL.md)** | GitHub / Awesome Copilot · `MIT` | Presales teams combine public hiring signals with deal notes to pinpoint unreached budget owners. Build tailored executive... | [Preview →](https://noumi.ai/resources/enterprise-account-and-economic-buyer-research?utm_source=github-skills) |
| **[`meeting-intelligence-from-notion-notes`](skills/meeting-intelligence-from-notion-notes/SKILL.md)** | OpenAI / Notion · `MIT / Apache-2.0` | Solutions engineers pull past Notion pages into a pre-call brief showing open decisions and stakeholder posture. Confirm w... | [Preview →](https://noumi.ai/resources/meeting-intelligence-from-notion-notes?utm_source=github-skills) |
| **[`strategic-account-planning-skill`](skills/strategic-account-planning-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Account executives and solutions engineers turn QBR notes and deployment wins into a shared DOCX expansion roadmap. Link n... | [Preview →](https://noumi.ai/resources/strategic-account-planning-skill?utm_source=github-skills) |
| **[`technical-research-synthesis-for-notion`](skills/technical-research-synthesis-for-notion/SKILL.md)** | OpenAI / Notion · `MIT / Apache-2.0` | Solutions architects combine internal Notion research notes into one cited due diligence report. Use it to align review bo... | [Preview →](https://noumi.ai/resources/technical-research-synthesis-for-notion?utm_source=github-skills) |

### Demo & prototypes

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/demo-storytelling](https://noumi.ai/resources/demo-storytelling?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`art-direction-for-customer-demo-interfaces`](skills/art-direction-for-customer-demo-interfaces/SKILL.md)** | Nutlope · `MIT` | Presales engineers apply this art direction skill to product positioning and screen copy to test distinct visual styles be... | [Preview →](https://noumi.ai/resources/art-direction-for-customer-demo-interfaces?utm_source=github-skills) |
| **[`clickable-customer-discovery-prototype-skill`](skills/clickable-customer-discovery-prototype-skill/SKILL.md)** | AWS Samples · `MIT-0` | Presales engineers pair customer workflow notes with this skill to produce a browser prototype. Run the resulting screens... | [Preview →](https://noumi.ai/resources/clickable-customer-discovery-prototype-skill?utm_source=github-skills) |
| **[`executive-sales-one-pager-creation-skill`](skills/executive-sales-one-pager-creation-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers combine buyer quotes, financial metrics, and deployment phases inside an AI assistant with this skill... | [Preview →](https://noumi.ai/resources/executive-sales-one-pager-creation-skill?utm_source=github-skills) |
| **[`interactive-architecture-playground-skill`](skills/interactive-architecture-playground-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales architects supply pricing variables and deployment tiers to this skill to build an HTML sandbox. Adjust assumptio... | [Preview →](https://noumi.ai/resources/interactive-architecture-playground-skill?utm_source=github-skills) |
| **[`interactive-customer-proof-of-concept-portal`](skills/interactive-customer-proof-of-concept-portal/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers turn agreed PoC scope and acceptance targets into a browser hub with this skill. Review gate evidence... | [Preview →](https://noumi.ai/resources/interactive-customer-proof-of-concept-portal?utm_source=github-skills) |
| **[`interactive-executive-dashboard-skill`](skills/interactive-executive-dashboard-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers pair PoV telemetry data and KPI rules with this AI skill to generate a filterable HTML value dashboard... | [Preview →](https://noumi.ai/resources/interactive-executive-dashboard-skill?utm_source=github-skills) |
| **[`interactive-html-prototype-for-design-review`](skills/interactive-html-prototype-for-design-review/SKILL.md)** | Plannotator · `MIT` | Solutions engineers pair UI requirements and sample records with this skill to produce a stateful HTML prototype. Test scr... | [Preview →](https://noumi.ai/resources/interactive-html-prototype-for-design-review?utm_source=github-skills) |
| **[`interactive-web-presentation-from-a-demo-storyline`](skills/interactive-web-presentation-from-a-demo-storyline/SKILL.md)** | Zara Zhang · `MIT` | Solutions engineers pair their demo narrative and buyer priorities with this AI skill to generate a browser-ready HTML dec... | [Preview →](https://noumi.ai/resources/interactive-web-presentation-from-a-demo-storyline?utm_source=github-skills) |
| **[`interface-design-research-for-a-demo-prototype`](skills/interface-design-research-for-a-demo-prototype/SKILL.md)** | NextLevelBuilder · `MIT` | Presales builders match buyer domain context and metric types against this skill's reference tables to pick a UI system be... | [Preview →](https://noumi.ai/resources/interface-design-research-for-a-demo-prototype?utm_source=github-skills) |
| **[`slidev-technical-demo-presentation-skill`](skills/slidev-technical-demo-presentation-skill/SKILL.md)** | Slidev · `MIT` | Presales engineers pair technical demo scripts and code snippets with this AI skill to produce Slidev Markdown slides and... | [Preview →](https://noumi.ai/resources/slidev-technical-demo-presentation-skill?utm_source=github-skills) |
| **[`technical-sales-objection-handling-skill`](skills/technical-sales-objection-handling-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales engineers feed live buyer pushback, approved proof points, and call notes into an AI assistant with this skill to... | [Preview →](https://noumi.ai/resources/technical-sales-objection-handling-skill?utm_source=github-skills) |

### PoC & mutual plans

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/poc-pov](https://noumi.ai/resources/poc-pov?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`deal-exit-criteria-and-advancement-review`](skills/deal-exit-criteria-and-advancement-review/SKILL.md)** | Anthropic · `Apache-2.0` | Presales engineers pair CRM notes, pilot evidence and stage rules with this skill in a compatible assistant to draft an ex... | [Preview →](https://noumi.ai/resources/deal-exit-criteria-and-advancement-review?utm_source=github-skills) |
| **[`human-reviewed-rag-workflow-for-an-n8n-poc`](skills/human-reviewed-rag-workflow-for-an-n8n-poc/SKILL.md)** | Romuald Czlonkowski · `MIT` | Presales engineers apply this skill in an AI assistant using a pilot automation brief and retrieval rules. Produce an n8n... | [Preview →](https://noumi.ai/resources/human-reviewed-rag-workflow-for-an-n8n-poc?utm_source=github-skills) |
| **[`mcp-server-design-for-an-integration-poc`](skills/mcp-server-design-for-an-integration-poc/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers run this skill in an AI coding client with a target API brief and pilot rules. Draft a narrow MCP inte... | [Preview →](https://noumi.ai/resources/mcp-server-design-for-an-integration-poc?utm_source=github-skills) |
| **[`mutual-action-plan-from-a-target-go-live-date`](skills/mutual-action-plan-from-a-target-go-live-date/SKILL.md)** | Anthropic · `Apache-2.0` | Presales engineers supply a target launch date, approval steps, and stakeholder owners to an AI assistant with this skill... | [Preview →](https://noumi.ai/resources/mutual-action-plan-from-a-target-go-live-date?utm_source=github-skills) |
| **[`n8n-integration-workflow-patterns-for-pilots`](skills/n8n-integration-workflow-patterns-for-pilots/SKILL.md)** | Romuald Czlonkowski · `MIT` | Solutions engineers use this skill in an AI assistant with pilot trigger, payload, and target system details. Pick a pract... | [Preview →](https://noumi.ai/resources/n8n-integration-workflow-patterns-for-pilots?utm_source=github-skills) |
| **[`poc-executive-readout-and-stakeholder-update`](skills/poc-executive-readout-and-stakeholder-update/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers feed a verified PoC test log and open constraints into a compatible assistant with this skill to produ... | [Preview →](https://noumi.ai/resources/poc-executive-readout-and-stakeholder-update?utm_source=github-skills) |

### Architecture & diagrams

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/architecture-diagrams](https://noumi.ai/resources/architecture-diagrams?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`architecture-threat-model-and-data-flow-review`](skills/architecture-threat-model-and-data-flow-review/SKILL.md)** | OpenAI · `MIT / Apache-2.0` | Security-minded solutions architects load this skill into an AI assistant with system diagrams and control notes to draft... | [Preview →](https://noumi.ai/resources/architecture-threat-model-and-data-flow-review?utm_source=github-skills) |
| **[`auto-routed-architecture-diagrams-in-draw-io`](skills/auto-routed-architecture-diagrams-in-draw-io/SKILL.md)** | Agents365-ai · `MIT` | Presales architects turn table schemas and service tiers into clean Draw.io layouts with routed connectors. Review the edi... | [Preview →](https://noumi.ai/resources/auto-routed-architecture-diagrams-in-draw-io?utm_source=github-skills) |
| **[`aws-architecture-diagrams-in-draw-io`](skills/aws-architecture-diagrams-in-draw-io/SKILL.md)** | AWS Labs · `Apache-2.0` | Turn AWS design notes into editable draw.io diagrams using an illustrative EventBridge, SQS, and Lambda order file without... | [Preview →](https://noumi.ai/resources/aws-architecture-diagrams-in-draw-io?utm_source=github-skills) |
| **[`azure-enterprise-infrastructure-planning-skill`](skills/azure-enterprise-infrastructure-planning-skill/SKILL.md)** | Microsoft · `MIT` | Enterprise architects combine workload sizing and IPAM constraints with this AI skill to draft an Azure landing-zone plan... | [Preview →](https://noumi.ai/resources/azure-enterprise-infrastructure-planning-skill?utm_source=github-skills) |
| **[`azure-resource-topology-and-mermaid-diagrams`](skills/azure-resource-topology-and-mermaid-diagrams/SKILL.md)** | Microsoft · `MIT` | Cloud engineers pair an exported Azure resource list with this AI skill to generate a Mermaid dependency diagram for brown... | [Preview →](https://noumi.ai/resources/azure-resource-topology-and-mermaid-diagrams?utm_source=github-skills) |
| **[`draw-io-diagram-creation-with-an-mcp-workspace`](skills/draw-io-diagram-creation-with-an-mcp-workspace/SKILL.md)** | JGraph / draw.io · `Apache-2.0` | Solutions engineers turn service lists and boundary notes into editable Draw.io diagrams for technical reviews. Pick a C4,... | [Preview →](https://noumi.ai/resources/draw-io-diagram-creation-with-an-mcp-workspace?utm_source=github-skills) |
| **[`editorial-diagram-design-for-technical-briefings`](skills/editorial-diagram-design-for-technical-briefings/SKILL.md)** | Cathryn Lavery · `MIT` | Presales engineers pair system notes and briefing goals with this skill in an AI assistant to select a visual structure an... | [Preview →](https://noumi.ai/resources/editorial-diagram-design-for-technical-briefings?utm_source=github-skills) |
| **[`google-cloud-security-architecture-review-skill`](skills/google-cloud-security-architecture-review-skill/SKILL.md)** | Google · `Apache-2.0` | Cloud architects pair this AI skill with a GCP resource inventory and control notes to build a structured security posture... | [Preview →](https://noumi.ai/resources/google-cloud-security-architecture-review-skill?utm_source=github-skills) |
| **[`google-cloud-solution-architecture-review-skill`](skills/google-cloud-solution-architecture-review-skill/SKILL.md)** | Google · `Apache-2.0` | Cloud architects feed customer workload requirements into an AI assistant with this skill to draft a Google Cloud blueprin... | [Preview →](https://noumi.ai/resources/google-cloud-solution-architecture-review-skill?utm_source=github-skills) |
| **[`html-visual-explanations-for-system-workflows`](skills/html-visual-explanations-for-system-workflows/SKILL.md)** | Nico Bailon · `MIT` | Solutions engineers turn state rules and failure paths into step-by-step HTML visuals for technical demos. Open the job qu... | [Preview →](https://noumi.ai/resources/html-visual-explanations-for-system-workflows?utm_source=github-skills) |
| **[`interactive-architecture-diagramming-with-archify`](skills/interactive-architecture-diagramming-with-archify/SKILL.md)** | Archify · `Apache-2.0 / MIT` | Solutions architects supply service lists, trust zones and traffic paths to an assistant running Archify to render interac... | [Preview →](https://noumi.ai/resources/interactive-architecture-diagramming-with-archify?utm_source=github-skills) |
| **[`live-excalidraw-architecture-workshop-canvas`](skills/live-excalidraw-architecture-workshop-canvas/SKILL.md)** | yctimlin · `MIT` | Solutions architects take discovery sketch notes and migration boundaries into an AI assistant to produce a structured Exc... | [Preview →](https://noumi.ai/resources/live-excalidraw-architecture-workshop-canvas?utm_source=github-skills) |
| **[`publish-mermaid-architecture-diagrams-in-word`](skills/publish-mermaid-architecture-diagrams-in-word/SKILL.md)** | GitHub · `MIT` | Enterprise architects turn Markdown design briefs and Mermaid code into formatted Word deliverables ready for formal custo... | [Preview →](https://noumi.ai/resources/publish-mermaid-architecture-diagrams-in-word?utm_source=github-skills) |
| **[`svg-architecture-sequence-and-data-flow-diagrams`](skills/svg-architecture-sequence-and-data-flow-diagrams/SKILL.md)** | Bybit Engineering · `MIT` | Solutions engineers turn technical specs into crisp SVG drawings for slide decks and docs. Compare component, sequence and... | [Preview →](https://noumi.ai/resources/svg-architecture-sequence-and-data-flow-diagrams?utm_source=github-skills) |
| **[`system-architecture-diagrams-with-stack-icons`](skills/system-architecture-diagrams-with-stack-icons/SKILL.md)** | caru-ini · `MIT` | Enterprise solutions engineers turn technology stack specs into layered architecture diagrams with recognizable icons. Com... | [Preview →](https://noumi.ai/resources/system-architecture-diagrams-with-stack-icons?utm_source=github-skills) |

### Integration & migration

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/integration-api-migration](https://noumi.ai/resources/integration-api-migration?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`zero-trust-and-vpn-migration-assessment-skill`](skills/zero-trust-and-vpn-migration-assessment-skill/SKILL.md)** | Cloudflare · `Apache-2.0` | Security solutions engineers feed legacy VPN rule inventories into an AI assistant using this skill to draft a Zero Trust... | [Preview →](https://noumi.ai/resources/zero-trust-and-vpn-migration-assessment-skill?utm_source=github-skills) |

### RFP, security & compliance

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/rfp-security-compliance](https://noumi.ai/resources/rfp-security-compliance?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`ai-impact-assessment-evidence-review-skill`](skills/ai-impact-assessment-evidence-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers answering buyer AI reviews can run this skill in a compatible AI assistant to turn deployment specs in... | [Preview →](https://noumi.ai/resources/ai-impact-assessment-evidence-review-skill?utm_source=github-skills) |
| **[`dpa-review-skill`](skills/dpa-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Deal teams feed a redlined customer DPA, service data flows, and playbook baselines into an AI assistant to draft a struct... | [Preview →](https://noumi.ai/resources/dpa-review-skill?utm_source=github-skills) |
| **[`enterprise-compliance-evidence-mapping-skill`](skills/enterprise-compliance-evidence-mapping-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions architects load customer privacy mandates, product controls, and audit artifacts into an AI workflow to produce... | [Preview →](https://noumi.ai/resources/enterprise-compliance-evidence-mapping-skill?utm_source=github-skills) |
| **[`enterprise-document-extraction-with-docling`](skills/enterprise-document-extraction-with-docling/SKILL.md)** | LF AI & Data / IBM Docling · `MIT` | Solutions engineers feed sample PDF or DOCX files to an AI agent with this skill to plan a Docling pipeline and output str... | [Preview →](https://noumi.ai/resources/enterprise-document-extraction-with-docling?utm_source=github-skills) |
| **[`rfp-compliance-matrix-excel-skill`](skills/rfp-compliance-matrix-excel-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Give an XLSX-capable AI assistant your RFP text and this ZIP package with paired reference examples to output a scored Exc... | [Preview →](https://noumi.ai/resources/rfp-compliance-matrix-excel-skill?utm_source=github-skills) |
| **[`rfp-evidence-planning-and-response-drafting-skill`](skills/rfp-evidence-planning-and-response-drafting-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales and capture leads feed solicitation rules and verified proof points to an AI agent to screen gate risks, map weig... | [Preview →](https://noumi.ai/resources/rfp-evidence-planning-and-response-drafting-skill?utm_source=github-skills) |
| **[`vendor-ai-security-review-skill`](skills/vendor-ai-security-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Security and presales engineers evaluating AI vendors can run this skill in an AI assistant to test questionnaire answers... | [Preview →](https://noumi.ai/resources/vendor-ai-security-review-skill?utm_source=github-skills) |
| **[`vendor-security-pdf-form-extraction-skill`](skills/vendor-security-pdf-form-extraction-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions and security engineers use this skill in a compatible AI agent to map PDF questionnaire fields and verify answer... | [Preview →](https://noumi.ai/resources/vendor-security-pdf-form-extraction-skill?utm_source=github-skills) |

### Business case & ROI

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/business-case-roi](https://noumi.ai/resources/business-case-roi?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`azure-and-ai-workload-cost-analysis-skill`](skills/azure-and-ai-workload-cost-analysis-skill/SKILL.md)** | Microsoft · `MIT` | Cloud architects supply Azure billing exports and AI token telemetry to a compatible agent with SKILL.md to produce a work... | [Preview →](https://noumi.ai/resources/azure-and-ai-workload-cost-analysis-skill?utm_source=github-skills) |
| **[`azure-architecture-cost-and-tco-estimation-skill`](skills/azure-architecture-cost-and-tco-estimation-skill/SKILL.md)** | Microsoft · `MIT` | Solutions architects use this AI skill to turn a target Azure BOM and on-premises baseline into a multi-year cost workbook... | [Preview →](https://noumi.ai/resources/azure-architecture-cost-and-tco-estimation-skill?utm_source=github-skills) |
| **[`azure-commitment-savings-and-tco-review-skill`](skills/azure-commitment-savings-and-tco-review-skill/SKILL.md)** | Microsoft · `MIT` | Solutions architects run customer Azure spend profiles through SKILL.md in an agent workspace to separate VM rightsizing f... | [Preview →](https://noumi.ai/resources/azure-commitment-savings-and-tco-review-skill?utm_source=github-skills) |
| **[`executive-business-case-presentation-skill`](skills/executive-business-case-presentation-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales teams pair ROI models and pilot benchmarks with this AI skill to build a CFO investment briefing deck tied direct... | [Preview →](https://noumi.ai/resources/executive-business-case-presentation-skill?utm_source=github-skills) |
| **[`executive-summary-writing-and-revision-skill`](skills/executive-summary-writing-and-revision-skill/SKILL.md)** | Siqi Chen / blader · `MIT` | Solutions engineers run rough proposal drafts through this AI editing skill to cut vague filler and anchor every line in c... | [Preview →](https://noumi.ai/resources/executive-summary-writing-and-revision-skill?utm_source=github-skills) |
| **[`trade-study-and-sensitivity-analysis-skill`](skills/trade-study-and-sensitivity-analysis-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers feed buyer criteria, hard constraints and cost inputs into this AI skill to produce a scored decision... | [Preview →](https://noumi.ai/resources/trade-study-and-sensitivity-analysis-skill?utm_source=github-skills) |

### Proposal, SOW & handoff

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/proposal-sow-handoff](https://noumi.ai/resources/proposal-sow-handoff?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`commercial-proposal-drafting-from-discovery-notes`](skills/commercial-proposal-drafting-from-discovery-notes/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers feed raw call notes and tiered pricing into an AI assistant with this skill to produce a scoped custom... | [Preview →](https://noumi.ai/resources/commercial-proposal-drafting-from-discovery-notes?utm_source=github-skills) |
| **[`nda-triage-and-redline-review-skill`](skills/nda-triage-and-redline-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales teams feed a customer NDA draft and playbook rules into this skill to produce a clause triage brief for legal esc... | [Preview →](https://noumi.ai/resources/nda-triage-and-redline-review-skill?utm_source=github-skills) |
| **[`saas-master-service-agreement-review-skill`](skills/saas-master-service-agreement-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers check customer MSA drafts against product limits to flag delivery traps, protect AI rights and prepare... | [Preview →](https://noumi.ai/resources/saas-master-service-agreement-review-skill?utm_source=github-skills) |
| **[`sales-to-customer-success-onboarding-handoff-skill`](skills/sales-to-customer-success-onboarding-handoff-skill/SKILL.md)** | GitHub / Awesome Copilot · `MIT` | Solutions engineers and account teams turn closed-won notes and contract terms into an actionable onboarding package befor... | [Preview →](https://noumi.ai/resources/sales-to-customer-success-onboarding-handoff-skill?utm_source=github-skills) |
| **[`word-statement-of-work-redlining-skill`](skills/word-statement-of-work-redlining-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers and deal leads use an AI assistant with this skill to translate legal review notes into native Word SO... | [Preview →](https://noumi.ai/resources/word-statement-of-work-redlining-skill?utm_source=github-skills) |

### Competitive intelligence

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/competitive-battlecards](https://noumi.ai/resources/competitive-battlecards?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`buyer-focused-competitive-intelligence-skill`](skills/buyer-focused-competitive-intelligence-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales teams turn deal notes and win-loss records into a buyer-centered battlecard pairing real evaluation triggers with... | [Preview →](https://noumi.ai/resources/buyer-focused-competitive-intelligence-skill?utm_source=github-skills) |
| **[`competitive-technical-profiling-and-battlecard-skill`](skills/competitive-technical-profiling-and-battlecard-skill/SKILL.md)** | Corey Haines · `MIT` | Presales teams assemble public technical docs, telemetry, and verified reviews with this skill to produce an evidence-audi... | [Preview →](https://noumi.ai/resources/competitive-technical-profiling-and-battlecard-skill?utm_source=github-skills) |
| **[`competitor-pricing-and-documentation-monitoring`](skills/competitor-pricing-and-documentation-monitoring/SKILL.md)** | Firecrawl · `ISC` | Solutions engineers feed target URLs and baseline snapshots into this skill to produce a dated pricing and documentation d... | [Preview →](https://noumi.ai/resources/competitor-pricing-and-documentation-monitoring?utm_source=github-skills) |
| **[`quarterly-win-loss-interview-analysis-skill`](skills/quarterly-win-loss-interview-analysis-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales leaders run this SKILL.md instruction set inside a compatible AI assistant with deal transcripts and CRM exports... | [Preview →](https://noumi.ai/resources/quarterly-win-loss-interview-analysis-skill?utm_source=github-skills) |
| **[`sales-enablement-objection-library-skill`](skills/sales-enablement-objection-library-skill/SKILL.md)** | Corey Haines · `MIT` | Presales and enablement leads feed raw deal objections and product proof into this skill to create diagnostic response scr... | [Preview →](https://noumi.ai/resources/sales-enablement-objection-library-skill?utm_source=github-skills) |

### Presales ops & QBR

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/presales-ops-qbr](https://noumi.ai/resources/presales-ops-qbr?utm_source=github-skills)

| Skill | Author & License | What It Produces | Worked Example |
| :--- | :--- | :--- | :--- |
| **[`account-expansion-and-whitespace-planning-skill`](skills/account-expansion-and-whitespace-planning-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers and account executives use division footprints and adoption data to separate verified expansion plays... | [Preview →](https://noumi.ai/resources/account-expansion-and-whitespace-planning-skill?utm_source=github-skills) |
| **[`confluence-and-jira-knowledge-search-skill`](skills/confluence-and-jira-knowledge-search-skill/SKILL.md)** | Atlassian · `Apache-2.0` | Solutions engineers combine customer questions with Confluence specs and Jira tickets in this skill to draft a source-cite... | [Preview →](https://noumi.ai/resources/confluence-and-jira-knowledge-search-skill?utm_source=github-skills) |
| **[`customer-health-review-and-qbr-preparation-skill`](skills/customer-health-review-and-qbr-preparation-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers and account teams use telemetry exports, ticket logs, and renewal dates to draft an internal health br... | [Preview →](https://noumi.ai/resources/customer-health-review-and-qbr-preparation-skill?utm_source=github-skills) |
| **[`customer-technical-escalation-briefing-skill`](skills/customer-technical-escalation-briefing-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers use incident logs and account impact data with this skill to write a P1 escalation brief for engineeri... | [Preview →](https://noumi.ai/resources/customer-technical-escalation-briefing-skill?utm_source=github-skills) |
| **[`customer-voice-and-executive-quote-extraction`](skills/customer-voice-and-executive-quote-extraction/SKILL.md)** | Anthropic · `Apache-2.0` | Solutions engineers run call transcripts and deal emails through this skill to compile verbatim customer quotes with sourc... | [Preview →](https://noumi.ai/resources/customer-voice-and-executive-quote-extraction?utm_source=github-skills) |
| **[`executive-deal-review-and-coaching-skill`](skills/executive-deal-review-and-coaching-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Presales and sales leaders use opportunity notes with this skill to audit MEDDPICC gaps, calibrate win odds, and draft a d... | [Preview →](https://noumi.ai/resources/executive-deal-review-and-coaching-skill?utm_source=github-skills) |
| **[`gtm-operating-cadence-and-executive-qbr-skill`](skills/gtm-operating-cadence-and-executive-qbr-skill/SKILL.md)** | GitHub · `MIT` | Presales leaders combine org profiles and annual targets with this skill to map recurring operating reviews and draft an e... | [Preview →](https://noumi.ai/resources/gtm-operating-cadence-and-executive-qbr-skill?utm_source=github-skills) |
| **[`notion-faq-and-decision-log-capture-skill`](skills/notion-faq-and-decision-log-capture-skill/SKILL.md)** | OpenAI · `MIT / Apache-2.0` | Solutions engineers run internal chat threads and review notes through this skill to draft reusable Notion FAQs and archit... | [Preview →](https://noumi.ai/resources/notion-faq-and-decision-log-capture-skill?utm_source=github-skills) |
| **[`portfolio-renewal-risk-and-retention-review-skill`](skills/portfolio-renewal-risk-and-retention-review-skill/SKILL.md)** | Anthropic · `Apache-2.0` | Retention leads and presales managers load a 90-day renewal export and adoption signals into an AI assistant to score at-r... | [Preview →](https://noumi.ai/resources/portfolio-renewal-risk-and-retention-review-skill?utm_source=github-skills) |


---

## Licensing & Attribution

- **Curated Skills (`skills/*`)**: Each skill is redistributed unmodified under its original upstream open-source license (`Apache-2.0`, `MIT`, `ISC`, `MIT-0`, etc.). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and each skill's `LICENSE_NOTICE.txt`.
- **Repository Tooling & Index (`scripts/`, `README.md`, `manifest.json`)**: Licensed by Noumi under [MIT](LICENSE).
- **Need full multi-file enterprise deal workflows?** Local single-file skills work well for standalone tasks. When a live enterprise pursuit spans a 200-page RFP, addendum revisions, call transcripts, and multi-file proposals that require quote-level source traceability and editable Word/Excel/PowerPoint outputs inside an isolated workspace, explore [Noumi](https://noumi.ai?utm_source=github-skills).

---

*Auto-synced daily from [`noumi.ai/resources/ai-skills`](https://noumi.ai/resources/ai-skills?utm_source=github-skills) (last synced: `2026-12-25`) · Curated open-source skills retain their [original upstream licenses](THIRD_PARTY_NOTICES.md).*
