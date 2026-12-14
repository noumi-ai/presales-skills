<p align="center">
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills&utm_medium=banner">
    <img src="assets/banner-presales-skills.png" alt="Noumi Presales AI Agent Skills — 76 SKILL.md Workflows" width="100%" />
  </a>
</p>

<p align="center">
  <a href="#what-this-repository-is"><strong>Overview</strong></a> ·
  <a href="#presales-scenarios--pain-points-solved"><strong>Pain Points Solved</strong></a> ·
  <a href="#quick-install"><strong>Quick Install</strong></a> ·
  <a href="#full-skills-directory-76-skills"><strong>All 76 Skills</strong></a> ·
  <a href="https://github.com/noumi-ai/presales-resources"><strong>165 Templates &amp; Resources</strong></a> ·
  <a href="https://noumi.ai/resources/ai-skills?utm_source=github-skills"><strong>Web Previews</strong></a>
</p>

# Presales AI Agent Skills (76 Production `SKILL.md` Workflows)

## What This Repository Is

**`noumi-ai/presales-skills`** is an open-source library of **76 structured AI Agent Skills (`SKILL.md`)** engineered specifically for B2B presales and technical sales workflows. Each skill follows the open [Agent Skills specification](https://skills.sh) so you can install it directly into **Claude Code, Cursor, Codex, OpenClaw, or Gemini CLI** and immediately turn raw deal inputs—RFPs, discovery transcripts, architecture notes, pricing sheets, and legal redlines—into client-ready presales deliverables.

All 76 skills are MIT-licensed and synced daily from the open-access [Noumi Free Presales Library](https://noumi.ai/resources/ai-skills?utm_source=github-skills) (where you can also inspect visual page previews and download worked DOCX/XLSX/Draw.io outputs with zero sign-up).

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
3. **Paired with editable templates &amp; visual worked examples** — pair these 76 AI skills with our companion repository [`noumi-ai/presales-resources`](https://github.com/noumi-ai/presales-resources) (87 editable Excel/Word/PPTX/Draw.io templates + 2 guides) or inspect finished outputs on [noumi.ai/resources](https://noumi.ai/resources/ai-skills?utm_source=github-skills).
4. **Zero email gate, MIT-licensed, and auto-synced daily** — inspect every instruction line in Git, fork for your own SE team, or install via CLI in 5 seconds.

---

## Quick Install

Install all **76 presales skills** into Claude Code, Cursor, Codex, OpenClaw, or Gemini CLI in one command:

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

## Full Skills Directory (76 Skills)

### Discovery & qualification

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/discovery-qualification](https://noumi.ai/resources/discovery-qualification?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`account-research-brief-for-a-first-sales-call`](skills/account-research-brief-for-a-first-sales-call/SKILL.md)** | Presales engineers pair CRM history, public company news, and role details to draft a first-call dossier. Use the output to test buy... | [Worked Example →](https://noumi.ai/resources/account-research-brief-for-a-first-sales-call?utm_source=github-skills) |
| **[`buying-committee-stakeholder-mapping-skill`](skills/buying-committee-stakeholder-mapping-skill/SKILL.md)** | Solutions engineers turn discovery notes and CRM records into a graded power map workbook. Spot missing sponsors and plan your next... | [Worked Example →](https://noumi.ai/resources/buying-committee-stakeholder-mapping-skill?utm_source=github-skills) |
| **[`codebase-and-documentation-knowledge-graph`](skills/codebase-and-documentation-knowledge-graph/SKILL.md)** | Solutions engineers map unfamiliar repositories and product docs into an interactive HTML graph. Use the node view to check module s... | [Worked Example →](https://noumi.ai/resources/codebase-and-documentation-knowledge-graph?utm_source=github-skills) |
| **[`deal-signal-and-pipeline-risk-review-skill`](skills/deal-signal-and-pipeline-risk-review-skill/SKILL.md)** | Presales leaders and deal teams compare weekly CRM snapshots to surface slipping opportunities. Build a prioritized risk watchlist w... | [Worked Example →](https://noumi.ai/resources/deal-signal-and-pipeline-risk-review-skill?utm_source=github-skills) |
| **[`discovery-call-preparation-brief`](skills/discovery-call-preparation-brief/SKILL.md)** | Account teams combine calendar invites, CRM history, and email threads into a structured pre-call brief. Assign role-specific questi... | [Worked Example →](https://noumi.ai/resources/discovery-call-preparation-brief?utm_source=github-skills) |
| **[`discovery-call-summary-and-follow-up-skill`](skills/discovery-call-summary-and-follow-up-skill/SKILL.md)** | Solutions engineers and AEs turn raw call transcripts into cited commitment lists and MEDDPICC updates. Review owners and dates befo... | [Worked Example →](https://noumi.ai/resources/discovery-call-summary-and-follow-up-skill?utm_source=github-skills) |
| **[`enterprise-account-and-economic-buyer-research`](skills/enterprise-account-and-economic-buyer-research/SKILL.md)** | Presales teams combine public hiring signals with deal notes to pinpoint unreached budget owners. Build tailored executive pitches t... | [Worked Example →](https://noumi.ai/resources/enterprise-account-and-economic-buyer-research?utm_source=github-skills) |
| **[`meeting-intelligence-from-notion-notes`](skills/meeting-intelligence-from-notion-notes/SKILL.md)** | Solutions engineers pull past Notion pages into a pre-call brief showing open decisions and stakeholder posture. Confirm who must jo... | [Worked Example →](https://noumi.ai/resources/meeting-intelligence-from-notion-notes?utm_source=github-skills) |
| **[`strategic-account-planning-skill`](skills/strategic-account-planning-skill/SKILL.md)** | Account executives and solutions engineers turn QBR notes and deployment wins into a shared DOCX expansion roadmap. Link new busines... | [Worked Example →](https://noumi.ai/resources/strategic-account-planning-skill?utm_source=github-skills) |
| **[`technical-research-synthesis-for-notion`](skills/technical-research-synthesis-for-notion/SKILL.md)** | Solutions architects combine internal Notion research notes into one cited due diligence report. Use it to align review boards and e... | [Worked Example →](https://noumi.ai/resources/technical-research-synthesis-for-notion?utm_source=github-skills) |

### Demo & prototypes

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/demo-storytelling](https://noumi.ai/resources/demo-storytelling?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`art-direction-for-customer-demo-interfaces`](skills/art-direction-for-customer-demo-interfaces/SKILL.md)** | Presales engineers apply this art direction skill to product positioning and screen copy to test distinct visual styles before build... | [Worked Example →](https://noumi.ai/resources/art-direction-for-customer-demo-interfaces?utm_source=github-skills) |
| **[`clickable-customer-discovery-prototype-skill`](skills/clickable-customer-discovery-prototype-skill/SKILL.md)** | Presales engineers pair customer workflow notes with this skill to produce a browser prototype. Run the resulting screens with buyer... | [Worked Example →](https://noumi.ai/resources/clickable-customer-discovery-prototype-skill?utm_source=github-skills) |
| **[`executive-sales-one-pager-creation-skill`](skills/executive-sales-one-pager-creation-skill/SKILL.md)** | Solutions engineers combine buyer quotes, financial metrics, and deployment phases inside an AI assistant with this skill to produce... | [Worked Example →](https://noumi.ai/resources/executive-sales-one-pager-creation-skill?utm_source=github-skills) |
| **[`interactive-architecture-playground-skill`](skills/interactive-architecture-playground-skill/SKILL.md)** | Presales architects supply pricing variables and deployment tiers to this skill to build an HTML sandbox. Adjust assumptions live wi... | [Worked Example →](https://noumi.ai/resources/interactive-architecture-playground-skill?utm_source=github-skills) |
| **[`interactive-customer-proof-of-concept-portal`](skills/interactive-customer-proof-of-concept-portal/SKILL.md)** | Solutions engineers turn agreed PoC scope and acceptance targets into a browser hub with this skill. Review gate evidence with the b... | [Worked Example →](https://noumi.ai/resources/interactive-customer-proof-of-concept-portal?utm_source=github-skills) |
| **[`interactive-executive-dashboard-skill`](skills/interactive-executive-dashboard-skill/SKILL.md)** | Solutions engineers pair PoV telemetry data and KPI rules with this AI skill to generate a filterable HTML value dashboard for execu... | [Worked Example →](https://noumi.ai/resources/interactive-executive-dashboard-skill?utm_source=github-skills) |
| **[`interactive-html-prototype-for-design-review`](skills/interactive-html-prototype-for-design-review/SKILL.md)** | Solutions engineers pair UI requirements and sample records with this skill to produce a stateful HTML prototype. Test screen transi... | [Worked Example →](https://noumi.ai/resources/interactive-html-prototype-for-design-review?utm_source=github-skills) |
| **[`interactive-web-presentation-from-a-demo-storyline`](skills/interactive-web-presentation-from-a-demo-storyline/SKILL.md)** | Solutions engineers pair their demo narrative and buyer priorities with this AI skill to generate a browser-ready HTML deck for exec... | [Worked Example →](https://noumi.ai/resources/interactive-web-presentation-from-a-demo-storyline?utm_source=github-skills) |
| **[`interface-design-research-for-a-demo-prototype`](skills/interface-design-research-for-a-demo-prototype/SKILL.md)** | Presales builders match buyer domain context and metric types against this skill's reference tables to pick a UI system before codin... | [Worked Example →](https://noumi.ai/resources/interface-design-research-for-a-demo-prototype?utm_source=github-skills) |
| **[`slidev-technical-demo-presentation-skill`](skills/slidev-technical-demo-presentation-skill/SKILL.md)** | Presales engineers pair technical demo scripts and code snippets with this AI skill to produce Slidev Markdown slides and synchroniz... | [Worked Example →](https://noumi.ai/resources/slidev-technical-demo-presentation-skill?utm_source=github-skills) |
| **[`technical-sales-objection-handling-skill`](skills/technical-sales-objection-handling-skill/SKILL.md)** | Presales engineers feed live buyer pushback, approved proof points, and call notes into an AI assistant with this skill to draft a m... | [Worked Example →](https://noumi.ai/resources/technical-sales-objection-handling-skill?utm_source=github-skills) |

### PoC & mutual plans

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/poc-pov](https://noumi.ai/resources/poc-pov?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`deal-exit-criteria-and-advancement-review`](skills/deal-exit-criteria-and-advancement-review/SKILL.md)** | Presales engineers pair CRM notes, pilot evidence and stage rules with this skill in a compatible assistant to draft an exit-criteri... | [Worked Example →](https://noumi.ai/resources/deal-exit-criteria-and-advancement-review?utm_source=github-skills) |
| **[`human-reviewed-rag-workflow-for-an-n8n-poc`](skills/human-reviewed-rag-workflow-for-an-n8n-poc/SKILL.md)** | Presales engineers apply this skill in an AI assistant using a pilot automation brief and retrieval rules. Produce an n8n RAG design... | [Worked Example →](https://noumi.ai/resources/human-reviewed-rag-workflow-for-an-n8n-poc?utm_source=github-skills) |
| **[`mcp-server-design-for-an-integration-poc`](skills/mcp-server-design-for-an-integration-poc/SKILL.md)** | Solutions engineers run this skill in an AI coding client with a target API brief and pilot rules. Draft a narrow MCP integration sp... | [Worked Example →](https://noumi.ai/resources/mcp-server-design-for-an-integration-poc?utm_source=github-skills) |
| **[`mutual-action-plan-from-a-target-go-live-date`](skills/mutual-action-plan-from-a-target-go-live-date/SKILL.md)** | Presales engineers supply a target launch date, approval steps, and stakeholder owners to an AI assistant with this skill to draft a... | [Worked Example →](https://noumi.ai/resources/mutual-action-plan-from-a-target-go-live-date?utm_source=github-skills) |
| **[`n8n-integration-workflow-patterns-for-pilots`](skills/n8n-integration-workflow-patterns-for-pilots/SKILL.md)** | Solutions engineers use this skill in an AI assistant with pilot trigger, payload, and target system details. Pick a practical n8n w... | [Worked Example →](https://noumi.ai/resources/n8n-integration-workflow-patterns-for-pilots?utm_source=github-skills) |
| **[`poc-executive-readout-and-stakeholder-update`](skills/poc-executive-readout-and-stakeholder-update/SKILL.md)** | Solutions engineers feed a verified PoC test log and open constraints into a compatible assistant with this skill to produce role-sp... | [Worked Example →](https://noumi.ai/resources/poc-executive-readout-and-stakeholder-update?utm_source=github-skills) |

### Architecture & diagrams

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/architecture-diagrams](https://noumi.ai/resources/architecture-diagrams?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`architecture-threat-model-and-data-flow-review`](skills/architecture-threat-model-and-data-flow-review/SKILL.md)** | Security-minded solutions architects load this skill into an AI assistant with system diagrams and control notes to draft a STRIDE t... | [Worked Example →](https://noumi.ai/resources/architecture-threat-model-and-data-flow-review?utm_source=github-skills) |
| **[`auto-routed-architecture-diagrams-in-draw-io`](skills/auto-routed-architecture-diagrams-in-draw-io/SKILL.md)** | Presales architects turn table schemas and service tiers into clean Draw.io layouts with routed connectors. Review the editable ERD... | [Worked Example →](https://noumi.ai/resources/auto-routed-architecture-diagrams-in-draw-io?utm_source=github-skills) |
| **[`aws-architecture-diagrams-in-draw-io`](skills/aws-architecture-diagrams-in-draw-io/SKILL.md)** | Turn AWS design notes into editable draw.io diagrams using an illustrative EventBridge, SQS, and Lambda order file without touching... | [Worked Example →](https://noumi.ai/resources/aws-architecture-diagrams-in-draw-io?utm_source=github-skills) |
| **[`azure-enterprise-infrastructure-planning-skill`](skills/azure-enterprise-infrastructure-planning-skill/SKILL.md)** | Enterprise architects combine workload sizing and IPAM constraints with this AI skill to draft an Azure landing-zone plan ready for... | [Worked Example →](https://noumi.ai/resources/azure-enterprise-infrastructure-planning-skill?utm_source=github-skills) |
| **[`azure-resource-topology-and-mermaid-diagrams`](skills/azure-resource-topology-and-mermaid-diagrams/SKILL.md)** | Cloud engineers pair an exported Azure resource list with this AI skill to generate a Mermaid dependency diagram for brownfield veri... | [Worked Example →](https://noumi.ai/resources/azure-resource-topology-and-mermaid-diagrams?utm_source=github-skills) |
| **[`draw-io-diagram-creation-with-an-mcp-workspace`](skills/draw-io-diagram-creation-with-an-mcp-workspace/SKILL.md)** | Solutions engineers turn service lists and boundary notes into editable Draw.io diagrams for technical reviews. Pick a C4, UML or Ku... | [Worked Example →](https://noumi.ai/resources/draw-io-diagram-creation-with-an-mcp-workspace?utm_source=github-skills) |
| **[`editorial-diagram-design-for-technical-briefings`](skills/editorial-diagram-design-for-technical-briefings/SKILL.md)** | Presales engineers pair system notes and briefing goals with this skill in an AI assistant to select a visual structure and draft cl... | [Worked Example →](https://noumi.ai/resources/editorial-diagram-design-for-technical-briefings?utm_source=github-skills) |
| **[`google-cloud-security-architecture-review-skill`](skills/google-cloud-security-architecture-review-skill/SKILL.md)** | Cloud architects pair this AI skill with a GCP resource inventory and control notes to build a structured security posture scorecard... | [Worked Example →](https://noumi.ai/resources/google-cloud-security-architecture-review-skill?utm_source=github-skills) |
| **[`google-cloud-solution-architecture-review-skill`](skills/google-cloud-solution-architecture-review-skill/SKILL.md)** | Cloud architects feed customer workload requirements into an AI assistant with this skill to draft a Google Cloud blueprint and serv... | [Worked Example →](https://noumi.ai/resources/google-cloud-solution-architecture-review-skill?utm_source=github-skills) |
| **[`html-visual-explanations-for-system-workflows`](skills/html-visual-explanations-for-system-workflows/SKILL.md)** | Solutions engineers turn state rules and failure paths into step-by-step HTML visuals for technical demos. Open the job queue replay... | [Worked Example →](https://noumi.ai/resources/html-visual-explanations-for-system-workflows?utm_source=github-skills) |
| **[`interactive-architecture-diagramming-with-archify`](skills/interactive-architecture-diagramming-with-archify/SKILL.md)** | Solutions architects supply service lists, trust zones and traffic paths to an assistant running Archify to render interactive syste... | [Worked Example →](https://noumi.ai/resources/interactive-architecture-diagramming-with-archify?utm_source=github-skills) |
| **[`live-excalidraw-architecture-workshop-canvas`](skills/live-excalidraw-architecture-workshop-canvas/SKILL.md)** | Solutions architects take discovery sketch notes and migration boundaries into an AI assistant to produce a structured Excalidraw bo... | [Worked Example →](https://noumi.ai/resources/live-excalidraw-architecture-workshop-canvas?utm_source=github-skills) |
| **[`publish-mermaid-architecture-diagrams-in-word`](skills/publish-mermaid-architecture-diagrams-in-word/SKILL.md)** | Enterprise architects turn Markdown design briefs and Mermaid code into formatted Word deliverables ready for formal customer securi... | [Worked Example →](https://noumi.ai/resources/publish-mermaid-architecture-diagrams-in-word?utm_source=github-skills) |
| **[`svg-architecture-sequence-and-data-flow-diagrams`](skills/svg-architecture-sequence-and-data-flow-diagrams/SKILL.md)** | Solutions engineers turn technical specs into crisp SVG drawings for slide decks and docs. Compare component, sequence and routing f... | [Worked Example →](https://noumi.ai/resources/svg-architecture-sequence-and-data-flow-diagrams?utm_source=github-skills) |
| **[`system-architecture-diagrams-with-stack-icons`](skills/system-architecture-diagrams-with-stack-icons/SKILL.md)** | Enterprise solutions engineers turn technology stack specs into layered architecture diagrams with recognizable icons. Compare the s... | [Worked Example →](https://noumi.ai/resources/system-architecture-diagrams-with-stack-icons?utm_source=github-skills) |

### Integration & migration

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/integration-api-migration](https://noumi.ai/resources/integration-api-migration?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`zero-trust-and-vpn-migration-assessment-skill`](skills/zero-trust-and-vpn-migration-assessment-skill/SKILL.md)** | Security solutions engineers feed legacy VPN rule inventories into an AI assistant using this skill to draft a Zero Trust assessment... | [Worked Example →](https://noumi.ai/resources/zero-trust-and-vpn-migration-assessment-skill?utm_source=github-skills) |

### RFP, security & compliance

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/rfp-security-compliance](https://noumi.ai/resources/rfp-security-compliance?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`ai-impact-assessment-evidence-review-skill`](skills/ai-impact-assessment-evidence-review-skill/SKILL.md)** | Solutions engineers answering buyer AI reviews can run this skill in a compatible AI assistant to turn deployment specs into an evid... | [Worked Example →](https://noumi.ai/resources/ai-impact-assessment-evidence-review-skill?utm_source=github-skills) |
| **[`dpa-review-skill`](skills/dpa-review-skill/SKILL.md)** | Deal teams feed a redlined customer DPA, service data flows, and playbook baselines into an AI assistant to draft a structured devia... | [Worked Example →](https://noumi.ai/resources/dpa-review-skill?utm_source=github-skills) |
| **[`enterprise-compliance-evidence-mapping-skill`](skills/enterprise-compliance-evidence-mapping-skill/SKILL.md)** | Solutions architects load customer privacy mandates, product controls, and audit artifacts into an AI workflow to produce an Excel c... | [Worked Example →](https://noumi.ai/resources/enterprise-compliance-evidence-mapping-skill?utm_source=github-skills) |
| **[`enterprise-document-extraction-with-docling`](skills/enterprise-document-extraction-with-docling/SKILL.md)** | Solutions engineers feed sample PDF or DOCX files to an AI agent with this skill to plan a Docling pipeline and output structured Ma... | [Worked Example →](https://noumi.ai/resources/enterprise-document-extraction-with-docling?utm_source=github-skills) |
| **[`rfp-compliance-matrix-excel-skill`](skills/rfp-compliance-matrix-excel-skill/SKILL.md)** | Give an XLSX-capable AI assistant your RFP text and this ZIP package with paired reference examples to output a scored Excel complia... | [Worked Example →](https://noumi.ai/resources/rfp-compliance-matrix-excel-skill?utm_source=github-skills) |
| **[`rfp-evidence-planning-and-response-drafting-skill`](skills/rfp-evidence-planning-and-response-drafting-skill/SKILL.md)** | Presales and capture leads feed solicitation rules and verified proof points to an AI agent to screen gate risks, map weights and dr... | [Worked Example →](https://noumi.ai/resources/rfp-evidence-planning-and-response-drafting-skill?utm_source=github-skills) |
| **[`vendor-ai-security-review-skill`](skills/vendor-ai-security-review-skill/SKILL.md)** | Security and presales engineers evaluating AI vendors can run this skill in an AI assistant to test questionnaire answers against co... | [Worked Example →](https://noumi.ai/resources/vendor-ai-security-review-skill?utm_source=github-skills) |
| **[`vendor-security-pdf-form-extraction-skill`](skills/vendor-security-pdf-form-extraction-skill/SKILL.md)** | Solutions and security engineers use this skill in a compatible AI agent to map PDF questionnaire fields and verify answers prior to... | [Worked Example →](https://noumi.ai/resources/vendor-security-pdf-form-extraction-skill?utm_source=github-skills) |

### Business case & ROI

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/business-case-roi](https://noumi.ai/resources/business-case-roi?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`azure-and-ai-workload-cost-analysis-skill`](skills/azure-and-ai-workload-cost-analysis-skill/SKILL.md)** | Cloud architects supply Azure billing exports and AI token telemetry to a compatible agent with SKILL.md to produce a workload cost... | [Worked Example →](https://noumi.ai/resources/azure-and-ai-workload-cost-analysis-skill?utm_source=github-skills) |
| **[`azure-architecture-cost-and-tco-estimation-skill`](skills/azure-architecture-cost-and-tco-estimation-skill/SKILL.md)** | Solutions architects use this AI skill to turn a target Azure BOM and on-premises baseline into a multi-year cost workbook ready for... | [Worked Example →](https://noumi.ai/resources/azure-architecture-cost-and-tco-estimation-skill?utm_source=github-skills) |
| **[`azure-commitment-savings-and-tco-review-skill`](skills/azure-commitment-savings-and-tco-review-skill/SKILL.md)** | Solutions architects run customer Azure spend profiles through SKILL.md in an agent workspace to separate VM rightsizing from commit... | [Worked Example →](https://noumi.ai/resources/azure-commitment-savings-and-tco-review-skill?utm_source=github-skills) |
| **[`executive-business-case-presentation-skill`](skills/executive-business-case-presentation-skill/SKILL.md)** | Presales teams pair ROI models and pilot benchmarks with this AI skill to build a CFO investment briefing deck tied directly to oper... | [Worked Example →](https://noumi.ai/resources/executive-business-case-presentation-skill?utm_source=github-skills) |
| **[`executive-summary-writing-and-revision-skill`](skills/executive-summary-writing-and-revision-skill/SKILL.md)** | Solutions engineers run rough proposal drafts through this AI editing skill to cut vague filler and anchor every line in concrete sc... | [Worked Example →](https://noumi.ai/resources/executive-summary-writing-and-revision-skill?utm_source=github-skills) |
| **[`trade-study-and-sensitivity-analysis-skill`](skills/trade-study-and-sensitivity-analysis-skill/SKILL.md)** | Solutions engineers feed buyer criteria, hard constraints and cost inputs into this AI skill to produce a scored decision memo with... | [Worked Example →](https://noumi.ai/resources/trade-study-and-sensitivity-analysis-skill?utm_source=github-skills) |

### Proposal, SOW & handoff

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/proposal-sow-handoff](https://noumi.ai/resources/proposal-sow-handoff?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`commercial-proposal-drafting-from-discovery-notes`](skills/commercial-proposal-drafting-from-discovery-notes/SKILL.md)** | Solutions engineers feed raw call notes and tiered pricing into an AI assistant with this skill to produce a scoped customer proposa... | [Worked Example →](https://noumi.ai/resources/commercial-proposal-drafting-from-discovery-notes?utm_source=github-skills) |
| **[`nda-triage-and-redline-review-skill`](skills/nda-triage-and-redline-review-skill/SKILL.md)** | Presales teams feed a customer NDA draft and playbook rules into this skill to produce a clause triage brief for legal escalation. | [Worked Example →](https://noumi.ai/resources/nda-triage-and-redline-review-skill?utm_source=github-skills) |
| **[`saas-master-service-agreement-review-skill`](skills/saas-master-service-agreement-review-skill/SKILL.md)** | Solutions engineers check customer MSA drafts against product limits to flag delivery traps, protect AI rights and prepare legal fal... | [Worked Example →](https://noumi.ai/resources/saas-master-service-agreement-review-skill?utm_source=github-skills) |
| **[`sales-to-customer-success-onboarding-handoff-skill`](skills/sales-to-customer-success-onboarding-handoff-skill/SKILL.md)** | Solutions engineers and account teams turn closed-won notes and contract terms into an actionable onboarding package before customer... | [Worked Example →](https://noumi.ai/resources/sales-to-customer-success-onboarding-handoff-skill?utm_source=github-skills) |
| **[`word-statement-of-work-redlining-skill`](skills/word-statement-of-work-redlining-skill/SKILL.md)** | Solutions engineers and deal leads use an AI assistant with this skill to translate legal review notes into native Word SOW redlines... | [Worked Example →](https://noumi.ai/resources/word-statement-of-work-redlining-skill?utm_source=github-skills) |

### Competitive intelligence

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/competitive-battlecards](https://noumi.ai/resources/competitive-battlecards?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`buyer-focused-competitive-intelligence-skill`](skills/buyer-focused-competitive-intelligence-skill/SKILL.md)** | Presales teams turn deal notes and win-loss records into a buyer-centered battlecard pairing real evaluation triggers with proof poi... | [Worked Example →](https://noumi.ai/resources/buyer-focused-competitive-intelligence-skill?utm_source=github-skills) |
| **[`competitive-technical-profiling-and-battlecard-skill`](skills/competitive-technical-profiling-and-battlecard-skill/SKILL.md)** | Presales teams assemble public technical docs, telemetry, and verified reviews with this skill to produce an evidence-audited compet... | [Worked Example →](https://noumi.ai/resources/competitive-technical-profiling-and-battlecard-skill?utm_source=github-skills) |
| **[`competitor-pricing-and-documentation-monitoring`](skills/competitor-pricing-and-documentation-monitoring/SKILL.md)** | Solutions engineers feed target URLs and baseline snapshots into this skill to produce a dated pricing and documentation diff report... | [Worked Example →](https://noumi.ai/resources/competitor-pricing-and-documentation-monitoring?utm_source=github-skills) |
| **[`quarterly-win-loss-interview-analysis-skill`](skills/quarterly-win-loss-interview-analysis-skill/SKILL.md)** | Presales leaders run this SKILL.md instruction set inside a compatible AI assistant with deal transcripts and CRM exports to draft a... | [Worked Example →](https://noumi.ai/resources/quarterly-win-loss-interview-analysis-skill?utm_source=github-skills) |
| **[`sales-enablement-objection-library-skill`](skills/sales-enablement-objection-library-skill/SKILL.md)** | Presales and enablement leads feed raw deal objections and product proof into this skill to create diagnostic response scripts for a... | [Worked Example →](https://noumi.ai/resources/sales-enablement-objection-library-skill?utm_source=github-skills) |

### Presales ops & QBR

> Full interactive previews & downloadable worked examples: [noumi.ai/resources/presales-ops-qbr](https://noumi.ai/resources/presales-ops-qbr?utm_source=github-skills)

| Skill | What It Produces | Install / Web Preview |
| :--- | :--- | :--- |
| **[`account-expansion-and-whitespace-planning-skill`](skills/account-expansion-and-whitespace-planning-skill/SKILL.md)** | Solutions engineers and account executives use division footprints and adoption data to separate verified expansion plays from uncon... | [Worked Example →](https://noumi.ai/resources/account-expansion-and-whitespace-planning-skill?utm_source=github-skills) |
| **[`confluence-and-jira-knowledge-search-skill`](skills/confluence-and-jira-knowledge-search-skill/SKILL.md)** | Solutions engineers combine customer questions with Confluence specs and Jira tickets in this skill to draft a source-cited technica... | [Worked Example →](https://noumi.ai/resources/confluence-and-jira-knowledge-search-skill?utm_source=github-skills) |
| **[`customer-health-review-and-qbr-preparation-skill`](skills/customer-health-review-and-qbr-preparation-skill/SKILL.md)** | Solutions engineers and account teams use telemetry exports, ticket logs, and renewal dates to draft an internal health brief before... | [Worked Example →](https://noumi.ai/resources/customer-health-review-and-qbr-preparation-skill?utm_source=github-skills) |
| **[`customer-technical-escalation-briefing-skill`](skills/customer-technical-escalation-briefing-skill/SKILL.md)** | Solutions engineers use incident logs and account impact data with this skill to write a P1 escalation brief for engineering and exe... | [Worked Example →](https://noumi.ai/resources/customer-technical-escalation-briefing-skill?utm_source=github-skills) |
| **[`customer-voice-and-executive-quote-extraction`](skills/customer-voice-and-executive-quote-extraction/SKILL.md)** | Solutions engineers run call transcripts and deal emails through this skill to compile verbatim customer quotes with source context... | [Worked Example →](https://noumi.ai/resources/customer-voice-and-executive-quote-extraction?utm_source=github-skills) |
| **[`executive-deal-review-and-coaching-skill`](skills/executive-deal-review-and-coaching-skill/SKILL.md)** | Presales and sales leaders use opportunity notes with this skill to audit MEDDPICC gaps, calibrate win odds, and draft a deal coachi... | [Worked Example →](https://noumi.ai/resources/executive-deal-review-and-coaching-skill?utm_source=github-skills) |
| **[`gtm-operating-cadence-and-executive-qbr-skill`](skills/gtm-operating-cadence-and-executive-qbr-skill/SKILL.md)** | Presales leaders combine org profiles and annual targets with this skill to map recurring operating reviews and draft an executive Q... | [Worked Example →](https://noumi.ai/resources/gtm-operating-cadence-and-executive-qbr-skill?utm_source=github-skills) |
| **[`notion-faq-and-decision-log-capture-skill`](skills/notion-faq-and-decision-log-capture-skill/SKILL.md)** | Solutions engineers run internal chat threads and review notes through this skill to draft reusable Notion FAQs and architecture dec... | [Worked Example →](https://noumi.ai/resources/notion-faq-and-decision-log-capture-skill?utm_source=github-skills) |
| **[`portfolio-renewal-risk-and-retention-review-skill`](skills/portfolio-renewal-risk-and-retention-review-skill/SKILL.md)** | Retention leads and presales managers load a 90-day renewal export and adoption signals into an AI assistant to score at-risk ARR an... | [Worked Example →](https://noumi.ai/resources/portfolio-renewal-risk-and-retention-review-skill?utm_source=github-skills) |


---

## Frequently Asked Questions (FAQ)

### What are the best open-source AI skills for Sales Engineers and Solution Consultants?
This repository (`noumi-ai/presales-skills`) provides 76 MIT-licensed `SKILL.md` workflows covering all 10 B2B presales stages—including RFP compliance matrices, AWS/Azure/GCP architecture diagrams in Draw.io and Mermaid, discovery call preparation, PoC portals, TCO/ROI models, DPA/security reviews, and SOW redlining.

### How do I install these presales skills in Claude Code, Cursor, Codex, or Gemini CLI?
Run `npx skills add noumi-ai/presales-skills` to install the full collection via the open `skills.sh` CLI, or add `--skill <skill-name>` to install an individual workflow directly into your agent's local skills directory.

### Are these presales skills free to use without signing up?
Yes. Every `SKILL.md` in this repository is MIT-licensed and free to clone, modify, and share internally. Companion editable Excel, Word, PowerPoint, and Draw.io templates are also available with zero email gate in [`noumi-ai/presales-resources`](https://github.com/noumi-ai/presales-resources) and at [noumi.ai/resources](https://noumi.ai/resources/ai-skills?utm_source=github-skills).

### When should I use local Agent Skills vs. a dedicated presales workspace like Noumi?
Local Agent Skills work best for fast, single-task runs on individual files inside your coding/CLI agent. When a live enterprise deal spans a 200-page RFP, shifting addendum emails, call recordings, and multi-file proposals that require quote-level source traceability and editable team outputs inside an encrypted, isolated workspace, you can run the full deal workflow in [Noumi](https://noumi.ai?utm_source=github-skills).

---

*Auto-synced daily from [`noumi.ai/resources/ai-skills`](https://noumi.ai/resources/ai-skills?utm_source=github-skills) (last synced: `2026-12-14`) · Licensed under [MIT](LICENSE).*
