"""ISO/IEC 42001:2023 Annex A rows (AI management system). Added 2026-11-27, Session 25, v3.7.0.

Planned in Session 23 (AUDIT-FINDINGS SS41.4), authored in SS43. Annex A has 38 controls under nine
objectives (A.2 to A.10); this module maps the ones where a product does or evidences the work and keeps
the policy, role, impact-assessment, and data-quality controls as coarse boundary rows. Control intent is
paraphrased: ISO text is copyrighted, and nothing from the standard is stored in reference/.

Edition: the first edition (2023) is current. Microsoft's ISO 42001 offering page and the Compliance
Manager regulations list both name ISO/IEC 42001:2023 (read 2026-11-27); iso.org refuses scripted clients,
so TRG-ISO42001-VERSION asks for a browser check. EN ISO/IEC 42001 is a European adoption of the same text.

Scope discipline: agent-level Defender posture needs Microsoft Agent 365 since 2026-07-01, and Purview's
"agentic workloads" licensing is still future tense in the service description, so no row rests on either.
Agent 365 and Microsoft Foundry appear only as reference-only related products.
"""
from common import (LIC, URLS, GOV, ENTRA_LIC, ENTRA_URLS, ENTRA_GOV, DEFENDER_LIC, DEFENDER_URLS,
                    DEFENDER_GOV, SENTINEL_LIC, SENTINEL_URLS, SENTINEL_GOV, MDC_LIC, MDC_URLS, MDC_GOV,
                    rel, prow)

FW = "iso-42001"
FW_VERSION = "2023"
D = "2026-11-27"

ISO = "https://www.iso.org/standard/81230.html"
ISO_OFFER = "https://learn.microsoft.com/compliance/regulatory/offering-iso-42001"

FRAMEWORK = {
    "id": FW,
    "name": "ISO/IEC 42001:2023",
    "full_name": "ISO/IEC 42001:2023 Information technology — Artificial intelligence — Management system (Annex A controls)",
    "version": "2023 (first edition; no amendment published)",
    "authority": "ISO/IEC JTC 1/SC 42",
    "official_source": ISO,
    "document_url": ISO,
    "compliance_manager_template": {"exists": True, "name": "ISO/IEC 42001:2023 (premium AI template)",
        "note": "Verified on the Compliance Manager regulations list 2026-11-27, under Premium AI templates. Using it counts toward the organization's premium template licenses.",
        "source": URLS["cm_regs"]},
    "domains": ["A.2 AI policies", "A.3 Internal organization", "A.4 Resources for AI systems",
                "A.5 Impact assessment", "A.6 AI system life cycle", "A.7 Data for AI systems",
                "A.8 Information for interested parties", "A.9 Use of AI systems", "A.10 Third parties"],
    "applies_to": "Organizations that develop, provide, or use AI systems and certify or align an AI management system to ISO/IEC 42001",
    "notes": ("Mapping covers Annex A controls where one of the six products does the work or evidences it, mostly for "
              "organizations deploying Microsoft Copilot, agents, and AI applications built on Azure. Policy, roles, impact "
              "assessment, and data-quality controls are management-system duties and sit in three boundary rows. The "
              "management-system clauses (4 to 10) are deliberately unmapped. Microsoft's own certification of its AI "
              "services covers Microsoft's management system, not the customer's."),
}


def r(product, id, ref, domain, intent, sol, cap, how, cfg, op, related, ext, cov, conf, lic, cloud, sources,
      licensing_model="per_user"):
    return prow(product, FW, FW_VERSION, id, ref, domain, intent, sol, cap, how, cfg, op, related, ext,
                cov, conf, lic, cloud, sources, D, licensing_model=licensing_model)


def boundary(id, ref, domain, intent, how, ext):
    return r("purview", id, ref, domain, intent, "None (boundary row)", "n/a", how, "n/a", "n/a", [], ext,
             "Not Covered", "High", "n/a", None, [ISO], licensing_model="n/a")


ROWS = [
    # ---- A.2 AI policies ------------------------------------------------------------------------------
    r("purview", "42001-a-2-2", "A.2.2", "A.2 AI policies",
      "Document an AI policy for the development or use of AI systems, aligned with the organization's other policies and reviewed at planned intervals.",
      "Compliance Manager",
      "The ISO/IEC 42001:2023 premium AI template builds an assessment of improvement actions against the standard, tracks their implementation and testing status, and stores the evidence uploaded for each",
      "Supplies evidence that the policy's commitments are being implemented and tracked, and gives the review a status record to work from. The policy itself, its approval, and its alignment with other organizational policies are management decisions written outside any product.",
      "ISO/IEC 42001:2023 assessment created from the premium AI template, scoped to the AI services in use",
      "Assessment progress and improvement-action status exported for the AI policy review",
      [],
      "Approved AI policy document; management review records",
      "Evidence Support Only", "Medium", LIC["cm"], GOV["cm"],
      [ISO, URLS["cm_regs"], URLS["cm_ai"]]),

    # ---- A.3 Internal organization (boundary) ---------------------------------------------------------
    boundary("42001-a-3-boundary", "A.3.2, A.3.3", "A.3 Internal organization",
      "Define and allocate roles and responsibilities for AI according to the organization's needs, and give people a process to report concerns about the organization's role in an AI system across its life cycle.",
      "Deliberate boundary row: assigning AI roles and running a concern-reporting process are organizational design. No mapped product performs them or produces evidence of them.",
      "AI governance roles and responsibilities; concern-reporting or speak-up process"),

    # ---- A.4 Resources for AI systems -----------------------------------------------------------------
    r("purview", "42001-a-4-2", "A.4.2", "A.4 Resources for AI systems",
      "Identify and document the resources each AI system needs at each life-cycle stage, and the other AI-related resources the organization relies on.",
      "DSPM",
      "AI observability in Data Security Posture Management lists the AI apps and agents with activity in the last 30 days, Microsoft and third-party, with how many are high risk, how many had sensitive interactions, and the policies governing each agent",
      "Keeps a living inventory of the AI apps and agents actually in use, which is the part of resource documentation that goes stale fastest. Models, training data, compute, tooling, and the people an AI system needs are documented elsewhere; an app that has had no activity in 30 days drops off the view.",
      "Data Security Posture Management set up with auditing and analytics on; collection policies for the non-Copilot AI apps in scope",
      "AI observability inventory exported each quarter and reconciled to the AI resource register",
      [rel("agent-365", "contributing", "The Agent 365 registry holds the complete agent inventory, including agents without activity (if licensed)"),
       rel("foundry", "contributing", "Agents built on Foundry appear in the inventory once their interactions reach Purview")],
      "AI resource register covering models, data, compute, tooling, and staff",
      "Partial Support", "Medium", LIC["dspm"], None,
      [ISO, URLS["dspm"], URLS["ai_agents"]]),

    r("entra", "42001-a-4-2-entra", "A.4.2", "A.4 Resources for AI systems",
      "Identify and document the resources each AI system needs at each life-cycle stage, and the other AI-related resources the organization relies on.",
      "Conditional Access & Authentication",
      "Microsoft Entra Agent ID gives each agent its own identity in the directory, created from an agent identity blueprint, with the permissions assigned to it; Conditional Access for agents then applies access policies to those agent identities",
      "Documents the identity and access each agent holds, which is the resource record an access review or incident needs, and lets Conditional Access keep agents to what was approved. Only agents built on Agent ID appear; agents that authenticate as ordinary app registrations or run outside Entra do not, and the identity record says nothing about the model, data, or compute behind the agent.",
      "Agents registered with Agent ID through blueprints; Conditional Access policies targeting agent identities, first in report-only mode",
      "Agent identity list with blueprints and permissions; Conditional Access sign-in logs for agent identities",
      [rel("agent-365", "contributing", "Conditional Access and identity governance for agents need an Agent 365 license; the Agent 365 registry also lists agents that have no Entra identity")],
      "AI resource register for non-identity resources; migration of legacy app registrations to Agent ID",
      "Partial Support", "Medium", "Agent identities: " + ENTRA_LIC["free"] + " " + ENTRA_LIC["agent_ca"], ENTRA_GOV["agent"],
      [ISO, ENTRA_URLS["agent_id"], ENTRA_URLS["agent_ca"], ENTRA_URLS["licensing"]]),

    r("defender-cloud", "42001-a-4-4-mdc", "A.4.4, A.4.5", "A.4 Resources for AI systems",
      "Document the tooling and the system and computing resources AI systems use.",
      "Defender CSPM",
      "AI security posture management discovers deployed AI workloads in Azure OpenAI, Azure AI Foundry, Azure Machine Learning, Amazon Bedrock, and Google Vertex AI into an AI bill of materials, and finds vulnerable generative AI libraries such as TensorFlow, PyTorch, and LangChain in code, infrastructure as code, and container images",
      "Produces the cloud-hosted part of the record automatically: which AI services, models, and libraries are deployed, and where. Tooling that runs outside the connected clouds, on-premises compute, and the capacity planning behind each resource stay in the supplier's own records.",
      "Defender CSPM on for the subscriptions and AWS or GCP connectors that host AI workloads; code repositories connected for library scanning",
      "AI bill of materials export attached to the AI resource register; AI library findings with remediation dates",
      [rel("foundry", "contributing", "Foundry accounts and projects appear in the AI bill of materials")],
      "AI resource register for tooling and compute outside the connected clouds",
      "Partial Support", "Medium", MDC_LIC["cspm"], MDC_GOV["ai"],
      [ISO, MDC_URLS["ai_spm"]], licensing_model="consumption"),

    # ---- A.5 Impact assessment (boundary) -------------------------------------------------------------
    boundary("42001-a-5-boundary", "A.5.2–A.5.5", "A.5 Impact assessment",
      "Run an AI system impact assessment process, document its results, and assess the potential effects of AI systems on individuals, groups, and society.",
      "Deliberate boundary row kept coarse (uniform verdict across the four controls): impact assessment is a judgment about consequences for people and society. No mapped product performs it; Compliance Manager can track the action, which A.2.2 already covers.",
      "AI system impact assessment methodology and records; responsible-AI review board"),

    # ---- A.6 AI system life cycle ---------------------------------------------------------------------
    r("defender-cloud", "42001-a-6-2-6-mdc", "A.6.2.6", "A.6 AI system life cycle",
      "Define what operating and monitoring an AI system involves, including repairs, updates, and support, and carry it out.",
      "Workload Protection Plans",
      "Defender for AI Services monitors Azure OpenAI and Azure AI model inference deployments in real time, using Azure AI Content Safety Prompt Shields and Microsoft threat intelligence, and alerts on jailbreak attempts, data leakage, data poisoning, and credential theft. Text only: image and audio are not scanned",
      "Implements the security part of operational monitoring for AI workloads hosted in Azure, with no detection engineering of the supplier's own. Monitoring for accuracy, drift, and harmful output that is not an attack, and the repair and update process, belong to the AI platform's evaluation tooling and the supplier's engineering.",
      "Defender for AI Services on for every subscription with AI deployments in scope; suspicious prompt evidence enabled",
      "AI alert history by deployment; triage and resolution record for each alert",
      [rel("foundry", "contributing", "Model deployments in Foundry are the resources monitored")],
      "Model quality and drift monitoring; change process for model and prompt updates",
      "Partial Support", "Medium", MDC_LIC["workload"], MDC_GOV["ai"],
      [ISO, MDC_URLS["ai"]], licensing_model="consumption"),

    r("sentinel", "42001-a-6-2-6-sentinel", "A.6.2.6", "A.6 AI system life cycle",
      "Define what operating and monitoring an AI system involves, including repairs, updates, and support, and carry it out.",
      "Analytics Rules & Detections",
      "Defender for Cloud AI alerts and Defender for Cloud Apps alerts ingest free; the Microsoft Copilot connector brings Copilot and other AI audit records into the CopilotActivity table, where scheduled analytics rules correlate AI activity with sign-in, endpoint, and other security data",
      "Extends AI monitoring past any single product: an AI alert can be correlated with the same user's other activity, and rules written against AI audit records catch patterns no product alerts on. It monitors security only; operational health and quality of the AI system are measured elsewhere.",
      "Microsoft Copilot and Defender connectors enabled; analytics rules over CopilotActivity and SecurityAlert",
      "Analytics rule inventory for AI activity; incidents raised by those rules with their resolution",
      [rel("defender-cloud", "contributing", "Defender for AI Services supplies the AI threat alerts", "Workload Protection Plans"),
       rel("purview", "contributing", "Purview Audit is the source of the AI interaction records", "Audit")],
      "Detection engineering for AI-specific patterns; AI operations monitoring",
      "Partial Support", "Medium", SENTINEL_LIC["ingest"] + " " + SENTINEL_LIC["free_benefit"], SENTINEL_GOV["portal"],
      [ISO, SENTINEL_URLS["copilot_table"], SENTINEL_URLS["billing"], SENTINEL_URLS["analytics"]],
      licensing_model="consumption"),

    r("purview", "42001-a-6-2-8", "A.6.2.8", "A.6 AI system life cycle",
      "Decide at which life-cycle phases an AI system keeps event logs, and keep them at least while it is in use.",
      "Audit",
      "Audit (Standard) records user interactions with Microsoft Copilot and with custom AI applications built on Microsoft Copilot Studio and Microsoft Foundry: who interacted, when, in which service, which files a response drew on, and whether a policy blocked access. Interactions with non-Microsoft AI applications are recorded under pay-as-you-go billing",
      "Directly implements event logging for the AI systems in its scope, in use and without configuration beyond auditing being on: each interaction is a searchable, retained record. AI systems outside that scope, and development and test phases, need their own logs, and Audit (Standard) keeps records for 180 days unless longer retention is licensed.",
      "Auditing on for the tenant; pay-as-you-go billing enabled where non-Microsoft AI applications are in scope",
      "Audit search export of AI interaction records for a sample period",
      [rel("foundry", "contributing", "Interaction records for custom AI applications built on Foundry are included in Audit (Standard)")],
      "Logging for AI systems outside Microsoft-supported apps; development and test logs",
      "Direct Support", "Medium", LIC["audit_std"], GOV["audit"],
      [ISO, URLS["audit_ai"], URLS["audit"]]),

    r("sentinel", "42001-a-6-2-8-sentinel", "A.6.2.8", "A.6 AI system life cycle",
      "Decide at which life-cycle phases an AI system keeps event logs, and keep them at least while it is in use.",
      "Log Retention & Data Lake",
      "Brings AI audit records (the CopilotActivity table), AI alerts, and the custom AI application's own logs into one workspace, with analytics-tier retention up to two years and data lake retention up to twelve",
      "Keeps AI event logs as long as the organization decides they are needed, beyond Purview Audit's default, and holds the logs of AI systems Purview does not see in the same place. It stores logs; whether each AI system emits the right events is decided in its own design.",
      "Microsoft Copilot connector and custom log ingestion for AI applications; table retention set to the logging decision for each AI system",
      "Table retention settings for AI log tables; sample query over the oldest retained period",
      [rel("purview", "contributing", "Purview Audit generates the AI interaction records Sentinel retains", "Audit")],
      "Event logging designed into each custom AI application",
      "Partial Support", "High", SENTINEL_LIC["ingest"] + " " + SENTINEL_LIC["retention"], SENTINEL_GOV["portal"],
      [ISO, SENTINEL_URLS["copilot_table"], SENTINEL_URLS["table_mgmt"]],
      licensing_model="consumption"),

    # ---- A.7 Data for AI systems ----------------------------------------------------------------------
    r("purview", "42001-a-7-2", "A.7.2", "A.7 Data for AI systems",
      "Define, document, and run data management processes for the data AI systems are developed and enhanced with.",
      "Information Protection",
      "Sensitivity labels and their usage rights apply to the content Microsoft Copilot and agents draw on: content a user can view but not extract is not summarized, and new content Copilot creates inherits the highest-priority label of its sources",
      "Carries a data-handling rule through to AI use for organizations whose AI systems are grounded in Microsoft 365 content: classification decided once governs what Copilot may read and how its output is labeled. Training and fine-tuning data for custom models, and the data management processes themselves, are outside it.",
      "Label taxonomy published with usage rights set for the most sensitive labels; labels applied to the sites and libraries Copilot grounds on",
      "Label coverage of Copilot grounding locations; Copilot-created items carrying inherited labels",
      [],
      "Data management process for training and fine-tuning data; data catalog for AI datasets",
      "Partial Support", "Medium", LIC["labels_manual"], None,
      [ISO, URLS["ai_copilot"], URLS["labels"]]),

    boundary("42001-a-7-boundary", "A.7.3–A.7.6", "A.7 Data for AI systems",
      "Document how data for AI systems is acquired and selected, define and ensure its quality, record its provenance, and define how it is prepared.",
      "Deliberate boundary row kept coarse (uniform verdict across the four controls): data acquisition, quality, provenance, and preparation for model development are data-engineering duties. No mapped product performs them; classification and labeling apply to the data but say nothing about its quality or origin.",
      "Data acquisition and selection criteria; data quality checks; provenance records; data preparation pipeline"),

    # ---- A.8 Information for interested parties -------------------------------------------------------
    r("defender-xdr", "42001-a-8-4-defender", "A.8.4", "A.8 Information for interested parties",
      "Plan and document how incidents involving an AI system are communicated to its users.",
      "Defender for Cloud Apps",
      "Defender for Cloud Apps raises dedicated detections for suspicious Microsoft Copilot interactions, such as sensitive data reached through Copilot from a risky IP address, and these correlate in the Defender portal into incidents with Defender for AI Services alerts and the organization's other alerts",
      "Gives the communication plan its input: an AI-related security incident arrives dated, scoped, and with the affected users identified, which is what a notification starts from. The plan, who is told, and what they are told are the organization's own; incidents that are not security events, such as a harmful output, raise nothing here.",
      "Defender for Cloud Apps connected to Microsoft 365; AI incidents tagged for the communication process",
      "AI-related incident records linked to the communications sent to affected users",
      [rel("defender-cloud", "contributing", "Defender for AI Services alerts for Azure-hosted AI workloads correlate into the same incidents", "Workload Protection Plans")],
      "AI incident communication plan; user notification templates",
      "Evidence Support Only", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [ISO, DEFENDER_URLS["ai_protect"], DEFENDER_URLS["incidents"]]),

    # ---- A.9 Use of AI systems ------------------------------------------------------------------------
    r("purview", "42001-a-9-2-dlp", "A.9.2", "A.9 Use of AI systems",
      "Define and document processes for the responsible use of AI systems.",
      "Data Loss Prevention",
      "DLP policies on the Microsoft Copilot location stop Copilot from answering prompts that contain chosen sensitive information types and from processing files and emails with chosen sensitivity labels; Endpoint DLP warns or blocks users pasting or uploading sensitive content to third-party generative AI sites",
      "Enforces the data-handling part of a responsible-use process at the moment of use, in Copilot and in browsers on onboarded devices. Responsible use also covers purposes, human oversight, and acceptable outputs, which the process defines and DLP cannot see.",
      "DLP policy on the Microsoft Copilot location for the most sensitive labels and information types; Endpoint DLP rule for the generative AI site group, first in simulation",
      "DLP match and override records for Copilot and generative AI sites from Activity explorer",
      [],
      "Responsible AI use policy; user guidance and training",
      "Partial Support", "High", LIC["dlp_copilot"] + "; " + LIC["dlp_endpoint"], GOV["dlp_endpoint"],
      [ISO, URLS["dlp_copilot"], URLS["dlp_endpoint"]]),

    r("purview", "42001-a-9-2-cc", "A.9.2", "A.9 Use of AI systems",
      "Define and document processes for the responsible use of AI systems.",
      "Communication Compliance",
      "Communication Compliance policies on generative AI locations review prompts and responses in Microsoft 365 Copilot and Copilot Chat, Copilot Studio agents, and connected AI apps for sensitive information, Prompt Shields matches, protected material, and inappropriate content, with reviewer remediation. Interactions outside Microsoft 365 Copilot are reviewed under pay-as-you-go billing",
      "Checks whether use matches the responsible-use process after the fact and gives reviewers a way to act on what they find, with users pseudonymized by default. It reviews what people typed and received; it does not judge whether an AI system was the right tool for the purpose.",
      "Detect Microsoft Copilot interactions policy, scoped to the users of AI systems in scope",
      "Policy match counts and remediation actions for AI interactions over the review period",
      [],
      "Responsible AI use policy; reviewer staffing and escalation",
      "Partial Support", "Medium", LIC["cc"], GOV["cc"],
      [ISO, URLS["cc_ai"]]),

    r("purview", "42001-a-9-2-irm", "A.9.2", "A.9 Use of AI systems",
      "Define and document processes for the responsible use of AI systems.",
      "Insider Risk Management",
      "The Risky AI usage policy template scores prompts and responses containing sensitive information in Microsoft 365 Copilot, Microsoft Copilot, and agents, and browsing to generative AI sites, which needs the Insider Risk browser extension; detections feed Adaptive Protection. Some generative AI indicators are pay-as-you-go",
      "Finds the users whose AI use departs from the process and ranks them for investigation, so enforcement can tighten for those users through Adaptive Protection. It points at risky people, not at the process or the AI system.",
      "Risky AI usage policy enabled with browsing indicators; Insider Risk extension deployed to Edge or the Purview extension to Chrome",
      "Alerts and cases from the Risky AI usage policy with their outcomes",
      [],
      "Responsible AI use policy; HR process for confirmed misuse",
      "Partial Support", "Medium", LIC["irm"], GOV["irm"],
      [ISO, URLS["irm_templates"]]),

    r("defender-xdr", "42001-a-9-4-defender", "A.9.4", "A.9 Use of AI systems",
      "Use AI systems according to their intended uses and the documentation that comes with them.",
      "Defender for Cloud Apps",
      "Cloud Discovery filters the more than a thousand generative AI apps in the cloud app catalog; marking an app Unsanctioned blocks it on devices onboarded to Defender for Endpoint, within about three hours, or warns and educates users instead",
      "Enforces the choice of which AI apps the organization has approved for use, on managed devices. Whether a sanctioned app is used for its intended purpose is beyond it; that is for the responsible-use process and the A.9.2 controls.",
      "Generative AI apps reviewed and tagged Sanctioned or Unsanctioned; Defender for Endpoint network protection on; discovery policy alerting on new generative AI apps",
      "Unsanctioned AI app list with block events; discovery alerts for new generative AI apps",
      [],
      "Approved AI app list with intended uses; process for requesting a new AI app",
      "Partial Support", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [ISO, DEFENDER_URLS["mdca_govern"], DEFENDER_URLS["mdca_mde_govern"]]),

    # ---- A.10 Third parties ---------------------------------------------------------------------------
    r("defender-xdr", "42001-a-10-3-defender", "A.10.3", "A.10 Third parties",
      "Make sure the services, products, and materials obtained from AI suppliers fit the organization's approach to responsible AI development and use.",
      "Defender for Cloud Apps",
      "The cloud app catalog gives each generative AI app a risk score built from more than 90 security, compliance, and legal risk factors, with the score's weights customizable",
      "Supplies evidence for the supplier review of AI SaaS apps: a consistent security and compliance profile to compare candidates on. Responsible-AI fit, contract terms, and the supplier's own AI practices are judged in the supplier assessment, not from the score.",
      "Risk score weights reviewed for the organization; generative AI category reviewed before an app is sanctioned",
      "Cloud app catalog risk profile exported into the AI supplier assessment",
      [rel("foundry", "contributing", "Models obtained through Foundry come from Microsoft and other model providers; their fit is assessed outside the catalog")],
      "AI supplier assessment and contract review",
      "Evidence Support Only", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [ISO, DEFENDER_URLS["mdca_risk_score"]]),
]
