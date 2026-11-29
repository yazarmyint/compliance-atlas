"""NIST AI RMF 1.0 rows (AI Risk Management Framework, NIST AI 100-1). Added 2026-11-29, Session 26, v3.8.0.

Planned and approved at the Session 26 Phase 1 checkpoint (AUDIT-FINDINGS SS44). Subcategory ids and wording are
verified against reference/nist-ai-100-1.pdf (and .txt), downloaded from nvlpubs.nist.gov on 2026-11-29; the
text is public domain. Rows cite AI RMF Core subcategories only. The Generative AI Profile (NIST AI 600-1, July
2024) is named in the framework notes as the companion profile, but no row cites its action ids.

Revision: NIST's AI RMF page says 1.0 "is being revised as part of the White House AI Action Plan", with no
draft published on 2026-11-29. Subcategory numbering could move when the revision ships, so
TRG-AI-RMF-REVISION runs on a 90-day clock.

Fit: GOVERN and MAP are organizational, so all of MAP and most of GOVERN sit in boundary rows. No row is
Direct: no subcategory is narrow enough for one product to carry it, and each product covers one slice of
"AI systems". Agent 365 and Microsoft Foundry appear only as reference-only related products, as in the
ISO/IEC 42001 module.
"""
from common import (LIC, URLS, GOV, ENTRA_LIC, ENTRA_URLS, ENTRA_GOV, DEFENDER_LIC, DEFENDER_URLS,
                    DEFENDER_GOV, SENTINEL_LIC, SENTINEL_URLS, SENTINEL_GOV, MDC_LIC, MDC_URLS, MDC_GOV,
                    rel, prow)

FW = "nist-ai-rmf"
FW_VERSION = "1.0"
D = "2026-11-29"

AIRMF = "https://www.nist.gov/itl/ai-risk-management-framework"
AIRMF_PDF = "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf"

FRAMEWORK = {
    "id": FW,
    "name": "NIST AI RMF 1.0",
    "full_name": "NIST Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1",
    "version": "1.0 (January 26, 2023); a revision is announced, with no draft published",
    "authority": "NIST",
    "official_source": AIRMF,
    "document_url": AIRMF_PDF,
    "compliance_manager_template": {"exists": True, "name": "NIST AI Risk Management Framework (RMF) 1.0 (premium AI template)",
        "note": "Verified on the Compliance Manager regulations list 2026-11-29. Using it counts toward the organization's premium template licenses.",
        "source": URLS["cm_regs"]},
    "domains": ["GOVERN", "MAP", "MEASURE", "MANAGE"],
    "applies_to": "US federal agencies and their contractors, and organizations that adopt the AI RMF as their AI risk management baseline (voluntary framework; outcome-based)",
    "notes": ("Rows cite AI RMF Core subcategories. The Generative AI Profile (NIST AI 600-1, July 2024) is the companion "
              "profile for generative AI and suggests actions under the same subcategories; its action ids are not cited. "
              "Subcategories are outcomes, so coverage reads as the share of the outcome each product carries for the AI "
              "systems it can see. MAP and most of GOVERN are organizational and sit in boundary rows. NIST has announced a "
              "revision of 1.0 under the White House AI Action Plan; on 2026-11-29 no draft had been published."),
}


def r(product, id, ref, domain, intent, sol, cap, how, cfg, op, related, ext, cov, conf, lic, cloud, sources,
      licensing_model="per_user"):
    return prow(product, FW, FW_VERSION, id, ref, domain, intent, sol, cap, how, cfg, op, related, ext,
                cov, conf, lic, cloud, sources, D, licensing_model=licensing_model)


def boundary(id, ref, domain, intent, how, ext):
    return r("purview", id, ref, domain, intent, "None (boundary row)", "n/a", how, "n/a", "n/a", [], ext,
             "Not Covered", "High", "n/a", None, [AIRMF_PDF], licensing_model="n/a")


ROWS = [
    # ---- GOVERN ---------------------------------------------------------------------------------------
    r("purview", "airmf-gv-1-1", "GOVERN 1.1", "GOVERN",
      "Understand, manage, and document the legal and regulatory requirements that apply to the organization's AI.",
      "Compliance Manager",
      "Premium AI templates for the NIST AI RMF 1.0, ISO/IEC 42001:2023, ISO/IEC 23894:2023, and the EU AI Act build assessments of improvement actions, track their implementation and testing status, and store the evidence uploaded for each",
      "Gives the requirements register a managed form: each AI framework or law the organization is held to becomes an assessment with owners, status, and evidence. Deciding which laws apply to which AI system is legal work done before the template is chosen.",
      "Assessments created from the premium AI templates that match the organization's obligations, scoped to the AI services in use",
      "Assessment inventory with improvement-action status, exported for the AI governance review",
      [],
      "Legal analysis of the AI laws and regulations that apply; AI obligations register ownership",
      "Evidence Support Only", "Medium", LIC["cm"], GOV["cm"],
      [AIRMF_PDF, URLS["cm_regs"], URLS["cm_ai"]]),

    r("purview", "airmf-gv-1-6", "GOVERN 1.6", "GOVERN",
      "Have mechanisms in place to inventory AI systems, resourced according to the organization's risk priorities.",
      "DSPM",
      "AI observability in Data Security Posture Management inventories the AI apps and agents with activity in the last 30 days, Microsoft and third-party, including agents in Microsoft Agent 365, with how many are high risk, how many had sensitive interactions, and the policies governing each agent",
      "Is an inventory mechanism for the AI the workforce actually uses, kept current from activity rather than from a register someone has to update. It sees AI apps and agents whose interactions reach Purview; models the organization builds and runs elsewhere, and apps with no activity in 30 days, are not on it.",
      "Data Security Posture Management set up with auditing and analytics on; collection policies for the non-Copilot AI apps in scope",
      "AI observability inventory exported each quarter and reconciled to the AI system inventory",
      [rel("agent-365", "contributing", "The Agent 365 registry holds the complete agent inventory, including agents without activity (if licensed)"),
       rel("foundry", "contributing", "Agents built on Foundry appear in the inventory once their interactions reach Purview")],
      "AI system inventory of record, covering systems outside Microsoft 365",
      "Partial Support", "Medium", LIC["dspm"], None,
      [AIRMF_PDF, URLS["dspm"], URLS["ai_agents"]]),

    r("entra", "airmf-gv-1-6-entra", "GOVERN 1.6", "GOVERN",
      "Have mechanisms in place to inventory AI systems, resourced according to the organization's risk priorities.",
      "Conditional Access & Authentication",
      "Microsoft Entra Agent ID gives each agent its own identity in the directory, created from an agent identity blueprint, so agent identities can be listed with their blueprint, owner, and assigned permissions",
      "Inventories agents by identity: every agent built on Agent ID is a directory object with the access it holds, which is the record an access review starts from. Agents that authenticate as ordinary app registrations, or run outside Entra, are not on the list, and the identity says nothing about the model or data behind the agent.",
      "Agents registered with Agent ID through blueprints, each with a named owner",
      "Agent identity list with blueprints, owners, and permissions, reconciled to the AI system inventory",
      [rel("agent-365", "contributing", "The Agent 365 registry also lists agents that have no Entra identity (if licensed)")],
      "AI system inventory of record; migration of legacy app registrations to Agent ID",
      "Partial Support", "Medium", "Agent identities: " + ENTRA_LIC["free"], ENTRA_GOV["agent"],
      [AIRMF_PDF, ENTRA_URLS["agent_id"], ENTRA_URLS["licensing"]]),

    r("defender-cloud", "airmf-gv-1-6-mdc", "GOVERN 1.6", "GOVERN",
      "Have mechanisms in place to inventory AI systems, resourced according to the organization's risk priorities.",
      "Defender CSPM",
      "AI security posture management discovers deployed AI workloads in Azure OpenAI, Azure AI Foundry, Azure Machine Learning, Amazon Bedrock, and Google Vertex AI into an AI bill of materials: application components, data, and AI artifacts from code to cloud",
      "Inventories the AI systems the organization hosts in its connected clouds automatically, which is the part a hand-kept register misses first. AI running on-premises or in unconnected clouds, and AI used as a SaaS app, stays out of it. Since July 1, 2026, discovering Foundry and third-party cloud agents needs Agent 365 rather than Defender CSPM.",
      "Defender CSPM on for the subscriptions and AWS or GCP connectors that host AI workloads",
      "AI bill of materials export reconciled to the AI system inventory",
      [rel("foundry", "contributing", "Foundry accounts and projects appear in the AI bill of materials"),
       rel("agent-365", "contributing", "Agent discovery and posture for Foundry and third-party cloud agents need an Agent 365 license since July 1, 2026")],
      "AI system inventory of record for AI outside the connected clouds",
      "Partial Support", "Medium", MDC_LIC["cspm"], MDC_GOV["ai"],
      [AIRMF_PDF, MDC_URLS["ai_spm"]], licensing_model="consumption"),

    r("defender-xdr", "airmf-gv-1-6-defender", "GOVERN 1.6", "GOVERN",
      "Have mechanisms in place to inventory AI systems, resourced according to the organization's risk priorities.",
      "Defender for Cloud Apps",
      "Cloud Discovery filters the Generative AI category of the cloud app catalog, which holds more than a thousand generative AI apps, to show which ones users reach from managed devices and network traffic, and discovery policies alert when a new one appears",
      "Inventories the third-party AI apps in use, including the ones nobody approved, which no internal register can list. It sees SaaS AI apps reached through the traffic it collects; AI built in-house and AI reached from unmanaged networks are outside it.",
      "Cloud Discovery fed by Defender for Endpoint or log collectors; discovery policy alerting on new generative AI apps",
      "Discovered generative AI apps with users and traffic volume, reconciled to the AI system inventory",
      [],
      "AI system inventory of record for in-house AI",
      "Partial Support", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [AIRMF_PDF, DEFENDER_URLS["ai_discover"], DEFENDER_URLS["mdca_govern"]]),

    r("defender-xdr", "airmf-gv-6-1-defender", "GOVERN 6.1", "GOVERN",
      "Have policies and procedures that address the AI risks of third-party entities, including the risk of infringing a third party's intellectual property or other rights.",
      "Defender for Cloud Apps",
      "The cloud app catalog gives each generative AI app a risk score built from more than 90 security, compliance, and legal risk factors, with the score's weights customizable",
      "Supplies evidence for the third-party AI procedure: a consistent security, compliance, and legal profile of each AI SaaS supplier to judge it on. The procedure, the contract terms, intellectual property risk, and the supplier's own AI practices are assessed outside the score.",
      "Risk score weights reviewed for the organization; generative AI category reviewed before an app is sanctioned",
      "Cloud app catalog risk profile exported into the third-party AI assessment",
      [rel("foundry", "contributing", "Models obtained through Foundry come from Microsoft and other model providers; their risk is assessed outside the catalog")],
      "Third-party AI risk policy; supplier assessment and contract review",
      "Evidence Support Only", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [AIRMF_PDF, DEFENDER_URLS["mdca_risk_score"]]),

    boundary("airmf-gv-boundary", "GOVERN 1.2–1.5, 1.7, 2.1–5.2, 6.2", "GOVERN",
      "Set AI risk policy, risk tolerance, and periodic review; decommission AI systems safely; assign roles, training, and executive accountability; bring diverse perspectives and human-AI oversight roles into decisions; build a risk-aware culture with testing and incident sharing; engage external AI actors; and plan contingencies for high-risk third-party AI.",
      "Deliberate boundary row kept coarse (uniform verdict across the subcategories): these are governance outcomes set by policy, people, and culture. No mapped product performs them; Compliance Manager can track the actions, which GOVERN 1.1 already covers.",
      "AI risk management policy and risk tolerance; AI roles, training, and accountability; stakeholder engagement process; third-party AI contingency plans"),

    # ---- MAP (boundary) -------------------------------------------------------------------------------
    boundary("airmf-mp-boundary", "MAP 1.1–5.2", "MAP",
      "Establish each AI system's context, purpose, users, and risk tolerance; categorize it; weigh its benefits and costs; map the risks of its components, including third-party data and software; and characterize its impacts on people, organizations, and society.",
      "Deliberate boundary row covering the whole function: mapping is a judgment about what an AI system is for and whom it affects. No mapped product performs it. The inventories under GOVERN 1.6 and the posture findings under MEASURE 2.7 are inputs to MAP 4, not the mapping itself.",
      "AI system context and impact assessments; categorization records; component risk mapping"),

    # ---- MEASURE --------------------------------------------------------------------------------------
    r("defender-cloud", "airmf-ms-2-4-mdc", "MEASURE 2.4", "MEASURE",
      "Monitor the functionality and behavior of the AI system and its components in production.",
      "Workload Protection Plans",
      "Defender for AI Services monitors Azure OpenAI and Azure AI model inference deployments in real time, using Azure AI Content Safety Prompt Shields and Microsoft threat intelligence, and alerts on jailbreak attempts, data leakage, data poisoning, and credential theft. Text only: image and audio are not scanned",
      "Monitors the security behavior of AI systems in production for workloads hosted in Azure, with no detection engineering of the organization's own. Accuracy, drift, and harmful output that is not an attack are measured by the AI platform's evaluation tooling, not here.",
      "Defender for AI Services on for every subscription with AI deployments in scope; suspicious prompt evidence enabled",
      "AI alert history by deployment; triage and resolution record for each alert",
      [rel("foundry", "contributing", "Model deployments in Foundry are the resources monitored")],
      "Model quality and drift monitoring in production",
      "Partial Support", "Medium", MDC_LIC["workload"], MDC_GOV["ai"],
      [AIRMF_PDF, MDC_URLS["ai"]], licensing_model="consumption"),

    r("sentinel", "airmf-ms-2-4-sentinel", "MEASURE 2.4", "MEASURE",
      "Monitor the functionality and behavior of the AI system and its components in production.",
      "Analytics Rules & Detections",
      "Defender for Cloud AI alerts and Defender for Cloud Apps alerts ingest free; the Microsoft Copilot connector brings Copilot and other AI audit records into the CopilotActivity table, where scheduled analytics rules correlate AI activity with sign-in, endpoint, and other security data",
      "Watches AI use in production across products: an AI alert is read alongside the same user's other activity, and rules over AI audit records catch patterns no single product alerts on. It monitors security behavior; whether the AI system performs as intended is measured elsewhere.",
      "Microsoft Copilot and Defender connectors enabled; analytics rules over CopilotActivity and SecurityAlert",
      "Analytics rule inventory for AI activity; incidents raised by those rules with their resolution",
      [rel("defender-cloud", "contributing", "Defender for AI Services supplies the AI threat alerts", "Workload Protection Plans"),
       rel("purview", "contributing", "Purview Audit is the source of the AI interaction records", "Audit")],
      "Detection engineering for AI-specific patterns; AI performance monitoring",
      "Partial Support", "Medium", SENTINEL_LIC["ingest"] + " " + SENTINEL_LIC["free_benefit"], SENTINEL_GOV["portal"],
      [AIRMF_PDF, SENTINEL_URLS["copilot_table"], SENTINEL_URLS["billing"], SENTINEL_URLS["analytics"]],
      licensing_model="consumption"),

    r("purview", "airmf-ms-2-4", "MEASURE 2.4", "MEASURE",
      "Monitor the functionality and behavior of the AI system and its components in production.",
      "Communication Compliance",
      "Communication Compliance policies on generative AI locations review prompts and responses in Microsoft 365 Copilot and Copilot Chat, Copilot Studio agents, and connected AI apps for sensitive information, Prompt Shields matches, protected material, and inappropriate content, with reviewer remediation. Interactions outside Microsoft 365 Copilot are reviewed under pay-as-you-go billing",
      "Monitors what an AI system actually says in production, not just who attacks it: responses carrying protected material or inappropriate content reach a reviewer, with users pseudonymized by default. It reviews matched interactions after the fact; systematic accuracy and reliability measurement is outside it.",
      "Detect Microsoft Copilot interactions policy, scoped to the users of the AI systems in scope",
      "Policy matches on AI responses and the remediation recorded for each over the review period",
      [],
      "AI output quality evaluation; reviewer staffing and escalation",
      "Partial Support", "Medium", LIC["cc"], GOV["cc"],
      [AIRMF_PDF, URLS["cc_ai"]]),

    r("defender-cloud", "airmf-ms-2-7-mdc", "MEASURE 2.7", "MEASURE",
      "Evaluate and document the security and resilience of the AI system.",
      "Defender CSPM",
      "AI security posture management assesses AI workloads and issues recommendations on identity, data security, and internet exposure, and attack path analysis follows how an attacker could reach grounding or fine-tuning data through them, across Azure, AWS, and GCP",
      "Evaluates the cloud security of AI workloads continuously and documents it as findings with severity and remediation, which is the infrastructure half of a security evaluation. Model-level testing such as red teaming, adversarial robustness, and resilience under failure is outside it.",
      "Defender CSPM on for the subscriptions and connectors hosting AI workloads; AI recommendations triaged into the remediation process",
      "AI security recommendations and attack paths with remediation status, attached to the AI system's security evaluation",
      [rel("foundry", "contributing", "Foundry resources are among the workloads assessed")],
      "AI red-teaming and adversarial testing; resilience testing",
      "Partial Support", "Medium", MDC_LIC["cspm"], MDC_GOV["ai"],
      [AIRMF_PDF, MDC_URLS["ai_spm"]], licensing_model="consumption"),

    r("purview", "airmf-ms-2-10", "MEASURE 2.10", "MEASURE",
      "Examine and document the privacy risk of the AI system.",
      "DSPM",
      "Data risk assessments in Data Security Posture Management find sensitive content that is overshared in the locations AI draws on, with default and custom assessments and remediation such as removing sharing links, and AI observability counts the sensitive interactions of each AI app and agent",
      "Examines the data-exposure part of privacy risk for AI grounded in Microsoft 365 content: what sensitive data an AI system could surface and to whom, and what sensitive data people are putting into AI. Privacy risk that comes from the model itself, such as memorization or inference about individuals, is assessed outside it.",
      "Default data risk assessment run for the locations Copilot grounds on; custom assessments for the most sensitive sites",
      "Data risk assessment results with remediation taken; sensitive interactions per AI app over the review period",
      [rel("priva", "contributing", "Privacy impact assessments for AI systems are a Priva or privacy-office activity")],
      "AI privacy impact assessment; privacy review of training data",
      "Partial Support", "Medium", LIC["dspm"], None,
      [AIRMF_PDF, URLS["dspm"]]),

    r("purview", "airmf-ms-3-1", "MEASURE 3.1", "MEASURE",
      "Have approaches, people, and documentation in place to regularly identify and track existing, unanticipated, and emergent AI risks in deployed contexts.",
      "Insider Risk Management",
      "The Risky AI usage policy template scores prompts and responses containing sensitive information in Microsoft 365 Copilot, Microsoft Copilot, and agents, and browsing to generative AI sites, which needs the Insider Risk browser extension; detections feed Adaptive Protection. Some generative AI indicators are pay-as-you-go",
      "Tracks one emergent AI risk over time, people's risky use of AI in the deployed environment, and ranks it by user so the trend is visible. Risks that come from the AI system itself, such as degrading performance or new failure modes, are tracked elsewhere.",
      "Risky AI usage policy enabled with browsing indicators; Insider Risk extension deployed to Edge or the Purview extension to Chrome",
      "Risky AI usage alerts and cases over time, reported to the AI risk register",
      [],
      "AI risk register with a tracking cadence; performance and failure tracking for each AI system",
      "Partial Support", "Medium", LIC["irm"], GOV["irm"],
      [AIRMF_PDF, URLS["irm_templates"]]),

    boundary("airmf-ms-boundary", "MEASURE 1.1–1.3, 2.1–2.3, 2.5, 2.6, 2.8, 2.9, 2.11–2.13, 3.2, 3.3, 4.1–4.3", "MEASURE",
      "Choose and apply metrics and independent assessment; test, evaluate, verify, and validate AI systems for performance, validity, reliability, safety, transparency, explainability, fairness, and environmental impact; track risks that are hard to measure; give users a way to report problems and appeal; and gather feedback on whether measurement works.",
      "Deliberate boundary row kept coarse (uniform verdict across the subcategories): testing, evaluation, verification, and validation of AI systems are done with model evaluation tooling and expert review. No mapped product performs them; the security, privacy, and monitoring slices that a product does carry are mapped separately under MEASURE 2.4, 2.7, 2.10, and 3.1.",
      "AI evaluation and validation program; fairness and explainability testing; user feedback and appeal process"),

    # ---- MANAGE ---------------------------------------------------------------------------------------
    r("defender-xdr", "airmf-mg-2-4-defender", "MANAGE 2.4", "MANAGE",
      "Have mechanisms in place and applied, with responsibilities assigned and understood, to supersede, disengage, or deactivate AI systems whose performance or outcomes are inconsistent with intended use.",
      "Defender for Cloud Apps",
      "Marking a generative AI app Unsanctioned blocks it on devices onboarded to Defender for Endpoint, scoped to device groups if needed, or warns and educates users instead; Zscaler, iboss, and other integrated gateways enforce the same block",
      "Is a disengage mechanism for third-party AI apps: one decision takes an AI app out of use across managed devices. It cannot switch off AI the organization runs itself, and devices off the managed estate are not covered.",
      "Defender for Endpoint network protection on; a documented decision path for unsanctioning an AI app",
      "Unsanctioned AI app list with the date and reason for each decision; block events",
      [],
      "Shutdown procedure for in-house AI systems; owner for each AI system",
      "Partial Support", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [AIRMF_PDF, DEFENDER_URLS["mdca_govern"], DEFENDER_URLS["mdca_mde_govern"]]),

    r("entra", "airmf-mg-2-4-entra", "MANAGE 2.4", "MANAGE",
      "Have mechanisms in place and applied, with responsibilities assigned and understood, to supersede, disengage, or deactivate AI systems whose performance or outcomes are inconsistent with intended use.",
      "Conditional Access & Authentication",
      "Conditional Access for agents evaluates agent identities like users: a policy can block every agent outside an approved blueprint, or block agents identified as high risk, from the resources Entra protects",
      "Is a disengage mechanism for agents: an agent behaving outside its intended use can be cut off from data and services by policy, without touching its code. Agents without an Agent ID identity are out of its reach, and blocking access stops the agent acting, not the model behind it.",
      "Conditional Access policies targeting agent identities, first in report-only mode; a documented decision path for blocking an agent",
      "Conditional Access policies for agents with sign-in logs showing blocked agent access",
      [rel("agent-365", "contributing", "Conditional Access for agents needs an Agent 365 license, or Microsoft 365 E7")],
      "Shutdown procedure for each agent; owner for each agent",
      "Partial Support", "Medium", ENTRA_LIC["agent_ca"], ENTRA_GOV["agent"],
      [AIRMF_PDF, ENTRA_URLS["agent_ca"], ENTRA_URLS["licensing"]]),

    r("purview", "airmf-mg-3-1", "MANAGE 3.1", "MANAGE",
      "Monitor the AI risks and benefits of third-party resources regularly, and apply and document risk controls.",
      "Data Loss Prevention",
      "DLP policies on the Microsoft Copilot location stop Copilot from answering prompts that contain chosen sensitive information types and from processing files and emails with chosen sensitivity labels; Endpoint DLP warns or blocks users pasting or uploading sensitive content to third-party generative AI sites",
      "Applies a documented data control to the third-party AI the workforce uses, Microsoft Copilot and generative AI websites alike, and records every match. Monitoring the supplier's benefits and other risks, such as model changes, is done in supplier management.",
      "DLP policy on the Microsoft Copilot location for the most sensitive labels and information types; Endpoint DLP rule for the generative AI site group, first in simulation",
      "DLP match and override records for Copilot and generative AI sites from Activity explorer",
      [],
      "Third-party AI supplier monitoring; user guidance on approved AI use",
      "Partial Support", "High", LIC["dlp_copilot"] + "; " + LIC["dlp_endpoint"], GOV["dlp_endpoint"],
      [AIRMF_PDF, URLS["dlp_copilot"], URLS["dlp_endpoint"]]),

    r("defender-cloud", "airmf-mg-3-2-mdc", "MANAGE 3.2", "MANAGE",
      "Monitor the pre-trained models used for development as part of the AI system's regular monitoring and maintenance.",
      "Defender CSPM",
      "The AI bill of materials lists the models deployed in the connected clouds, and Defender CSPM finds vulnerable generative AI libraries such as TensorFlow, PyTorch, and LangChain in code, infrastructure as code, and container images. AI model scanning, in preview as part of the Defender for AI Services plan, scans models in Azure Machine Learning workspaces and registries for embedded malware, unsafe operators, and exposed secrets",
      "Keeps pre-trained models and the libraries around them under security monitoring: which models are deployed, which dependencies are vulnerable, and, for models in Azure Machine Learning, whether a model file itself is unsafe. Whether a pre-trained model still performs as expected, and its licensing and provenance, are monitored elsewhere.",
      "Defender CSPM on for the subscriptions hosting AI workloads; code repositories connected; AI model security enabled where Azure Machine Learning registries are in scope",
      "Model inventory from the AI bill of materials; library and model-scan findings with remediation dates",
      [rel("foundry", "contributing", "Models deployed through Foundry appear in the AI bill of materials")],
      "Model performance monitoring; model provenance and license records",
      "Partial Support", "Medium", MDC_LIC["cspm"] + " AI model scanning: " + MDC_LIC["workload"], MDC_GOV["ai"],
      [AIRMF_PDF, MDC_URLS["ai_spm"], MDC_URLS["ai_model"]], licensing_model="consumption"),

    r("purview", "airmf-mg-4-1", "MANAGE 4.1", "MANAGE",
      "Implement post-deployment monitoring plans, including ways to capture and evaluate input from users and other AI actors, appeal and override, decommissioning, incident response, recovery, and change management.",
      "Audit",
      "Audit (Standard) records user interactions with Microsoft Copilot and with custom AI applications built on Microsoft Copilot Studio and Microsoft Foundry: who interacted, when, in which service, which files a response drew on, and whether a policy blocked access. Interactions with non-Microsoft AI applications are recorded under pay-as-you-go billing",
      "Supplies the record post-deployment monitoring and incident response work from: every interaction with the AI systems in its scope is searchable without configuration beyond auditing being on. The monitoring plan, user feedback, appeal, and change management are processes built around it, and Audit (Standard) keeps records for 180 days unless longer retention is licensed.",
      "Auditing on for the tenant; pay-as-you-go billing enabled where non-Microsoft AI applications are in scope",
      "Audit search export of AI interaction records used in a post-deployment review or incident",
      [rel("foundry", "contributing", "Interaction records for custom AI applications built on Foundry are included in Audit (Standard)")],
      "Post-deployment monitoring plan; user feedback and appeal channels; change management for AI systems",
      "Partial Support", "Medium", LIC["audit_std"], GOV["audit"],
      [AIRMF_PDF, URLS["audit_ai"], URLS["audit"]]),

    r("sentinel", "airmf-mg-4-1-sentinel", "MANAGE 4.1", "MANAGE",
      "Implement post-deployment monitoring plans, including ways to capture and evaluate input from users and other AI actors, appeal and override, decommissioning, incident response, recovery, and change management.",
      "Log Retention & Data Lake",
      "Brings AI audit records (the CopilotActivity table), AI alerts, and the custom AI application's own logs into one workspace, with analytics-tier retention up to two years and data lake retention up to twelve",
      "Carries the monitoring record for as long as the plan needs it and for AI systems Purview does not see, so incident response and post-deployment reviews can reach back past Audit's default. It holds and queries the data; the plan, and what each AI system logs, are designed elsewhere.",
      "Microsoft Copilot connector and custom log ingestion for AI applications; table retention set to the monitoring plan",
      "Table retention settings for AI log tables; sample query over the oldest retained period",
      [rel("purview", "contributing", "Purview Audit generates the AI interaction records Sentinel retains", "Audit")],
      "Post-deployment monitoring plan; logging designed into each custom AI application",
      "Partial Support", "High", SENTINEL_LIC["ingest"] + " " + SENTINEL_LIC["retention"], SENTINEL_GOV["portal"],
      [AIRMF_PDF, SENTINEL_URLS["copilot_table"], SENTINEL_URLS["table_mgmt"]],
      licensing_model="consumption"),

    r("defender-xdr", "airmf-mg-4-3-defender", "MANAGE 4.3", "MANAGE",
      "Communicate incidents and errors to relevant AI actors, including affected communities, and follow and document processes for tracking, responding to, and recovering from them.",
      "Defender for Cloud Apps",
      "Defender for Cloud Apps raises dedicated detections for suspicious Microsoft Copilot interactions, such as sensitive data reached through Copilot from a risky IP address, and these correlate in the Defender portal into incidents with Defender for AI Services alerts and the organization's other alerts, each with a status, owner, and activity log",
      "Gives AI security incidents a tracked, documented response: each incident has an owner, a status, and a record of what was done. Errors that are not security events, such as a wrong or harmful output, raise nothing here, and communicating with affected people is the organization's own process.",
      "Defender for Cloud Apps connected to Microsoft 365; AI-related incidents tagged and assigned in the Defender portal",
      "AI-related incident records with status history and resolution, linked to the communications sent",
      [rel("defender-cloud", "contributing", "Defender for AI Services alerts for Azure-hosted AI workloads correlate into the same incidents", "Workload Protection Plans")],
      "AI incident communication plan; process for AI errors that are not security incidents",
      "Partial Support", "Medium", DEFENDER_LIC["mdca"], DEFENDER_GOV["mdca"],
      [AIRMF_PDF, DEFENDER_URLS["ai_protect"], DEFENDER_URLS["incidents"]]),

    boundary("airmf-mg-boundary", "MANAGE 1.1–1.4, 2.1–2.3, 4.2", "MANAGE",
      "Decide whether each AI system should proceed; prioritize, plan, and document responses to AI risks and residual risk; weigh resources and non-AI alternatives; sustain the value of deployed AI; respond to previously unknown risks; and build continual improvement into AI system updates.",
      "Deliberate boundary row kept coarse (uniform verdict across the subcategories): risk treatment decisions and continual improvement are management decisions. No mapped product makes them; the mechanisms a product supplies are mapped separately under MANAGE 2.4, 3.1, 3.2, 4.1, and 4.3.",
      "AI risk treatment plans and go or no-go decisions; residual risk records; continual improvement process"),
]
