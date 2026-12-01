STAGES = [
    ("01", "intake-alignment", "Intake & Alignment"),
    ("02", "market-intelligence", "Market Intelligence"),
    ("03", "audience-icp", "Audience & ICP"),
    ("04", "positioning-messaging", "Positioning & Messaging"),
    ("05", "pricing-packaging", "Pricing & Packaging"),
    ("06", "gtm-strategy", "GTM Strategy"),
    ("07", "sales-enablement", "Sales Enablement"),
    ("08", "launch-activation", "Launch & Activation"),
    ("09", "measure-optimize", "Measure & Optimize"),
    ("10", "learn-refresh", "Learn & Refresh"),
]

AGENTS = {
    "pmm-orchestrator": "PMM Orchestrator",
    "stakeholder-alignment-lead": "Stakeholder Alignment Lead",
    "product-context-analyst": "Product Context Analyst",
    "market-research-analyst": "Market Research Analyst",
    "competitive-intelligence-analyst": "Competitive Intelligence Analyst",
    "customer-insights-agent": "Customer Insights Agent",
    "icp-strategist": "ICP Strategist",
    "persona-researcher": "Persona Researcher",
    "buyer-journey-designer": "Buyer Journey Designer",
    "positioning-strategist": "Positioning Strategist",
    "messaging-architect": "Messaging Architect",
    "pricing-strategist": "Pricing Strategist",
    "packaging-analyst": "Packaging Analyst",
    "value-modeling-agent": "Value Modeling Agent",
    "gtm-strategist": "GTM Strategist",
    "channel-planner": "Channel Planner",
    "campaign-architect": "Campaign Architect",
    "sales-enablement-agent": "Sales Enablement Agent",
    "battlecard-writer": "Battlecard Writer",
    "pitch-narrative-designer": "Pitch Narrative Designer",
    "launch-manager": "Launch Manager",
    "readiness-assessor": "Readiness Assessor",
    "communications-lead": "Communications Lead",
    "performance-analyst": "Performance Analyst",
    "experimentation-lead": "Experimentation Lead",
    "adoption-insights-agent": "Adoption Insights Agent",
    "retrospective-facilitator": "Retrospective Facilitator",
    "win-loss-analyst": "Win/Loss Analyst",
    "knowledge-curator": "Knowledge Curator",
    "governance-check": "Governance Check",
    "pmm-publisher": "Publisher",
    "discovery-researcher": "Discovery Researcher",
    "campaign-manager": "Campaign Manager",
    "social-media-marketing-manager": "Social Media Marketing Manager",
    "campaign-tracker": "Campaign Tracker",
    "video-campaign-agent": "Video Campaign Agent",
}

# slug: (name, stage, owner, contributors, upstream, previous-cycle upstream)
T = {}
def t(slug, name, stage, owner, contrib, up, prev=()):
    T[slug] = dict(name=name, stage=stage, owner=owner, contrib=list(contrib), up=list(up), prev=list(prev))

t("initiative-brief", "Initiative Brief", "01", "product-context-analyst", ["pmm-orchestrator", "stakeholder-alignment-lead"], [],
  ["launch-retrospective", "win-loss-synthesis", "messaging-refresh-recommendations"])
t("objectives-success-criteria", "Objectives & Success Criteria", "01", "stakeholder-alignment-lead", ["pmm-orchestrator"], ["initiative-brief"])
t("stakeholder-map", "Stakeholder Map", "01", "stakeholder-alignment-lead", [], ["initiative-brief"])
t("context-gap-assessment", "Context Gap Assessment", "01", "pmm-orchestrator", ["product-context-analyst"],
  ["initiative-brief", "objectives-success-criteria", "stakeholder-map"])

t("market-landscape", "Market Landscape", "02", "market-research-analyst", [], ["initiative-brief", "context-gap-assessment"])
t("competitor-profiles", "Competitor Profiles", "02", "competitive-intelligence-analyst", [],
  ["initiative-brief", "context-gap-assessment", "market-landscape"])
t("discovery-plan", "Discovery Plan", "02", "discovery-researcher", ["customer-insights-agent"],
  ["initiative-brief", "context-gap-assessment"], ["win-loss-synthesis"])
t("interview-guide", "Interview Guide", "02", "discovery-researcher", [], ["discovery-plan"])
t("customer-insight-synthesis", "Customer Insight Synthesis", "02", "customer-insights-agent", ["discovery-researcher"],
  ["initiative-brief", "context-gap-assessment", "discovery-plan", "interview-guide"], ["win-loss-synthesis"])
t("trend-brief", "Trend Brief", "02", "market-research-analyst", [], ["context-gap-assessment", "market-landscape"])

t("icp-definition", "ICP Definition", "03", "icp-strategist", [],
  ["initiative-brief", "objectives-success-criteria", "context-gap-assessment", "market-landscape", "customer-insight-synthesis"])
t("persona-profiles", "Persona Profiles", "03", "persona-researcher", ["customer-insights-agent"], ["icp-definition", "customer-insight-synthesis"])
t("buying-committee-map", "Buying Committee Map", "03", "icp-strategist", ["persona-researcher"], ["icp-definition", "persona-profiles"])
t("buyer-journey", "Buyer Journey", "03", "buyer-journey-designer", ["persona-researcher"],
  ["persona-profiles", "buying-committee-map", "customer-insight-synthesis"])

t("positioning-statement", "Positioning Statement", "04", "positioning-strategist", ["competitive-intelligence-analyst", "customer-insights-agent"],
  ["icp-definition", "competitor-profiles", "customer-insight-synthesis", "market-landscape", "trend-brief"])
t("value-proposition-framework", "Value Proposition Framework", "04", "positioning-strategist", ["messaging-architect", "customer-insights-agent"],
  ["positioning-statement", "persona-profiles", "customer-insight-synthesis"])
t("differentiation-matrix", "Differentiation Matrix", "04", "positioning-strategist", ["competitive-intelligence-analyst"],
  ["competitor-profiles", "positioning-statement"])
t("messaging-house", "Messaging House", "04", "messaging-architect", ["competitive-intelligence-analyst", "customer-insights-agent"],
  ["positioning-statement", "value-proposition-framework", "differentiation-matrix"])
t("audience-specific-narratives", "Audience-Specific Narratives", "04", "messaging-architect", ["competitive-intelligence-analyst", "customer-insights-agent"],
  ["messaging-house", "persona-profiles", "buying-committee-map", "buyer-journey"])

t("value-metric-analysis", "Value Metric Analysis", "05", "value-modeling-agent", ["pricing-strategist"],
  ["icp-definition", "value-proposition-framework", "customer-insight-synthesis"])
t("packaging-options", "Packaging Options", "05", "packaging-analyst", [], ["value-metric-analysis", "persona-profiles", "competitor-profiles"])
t("pricing-rationale", "Pricing Rationale", "05", "pricing-strategist", ["value-modeling-agent"],
  ["value-metric-analysis", "packaging-options", "competitor-profiles", "positioning-statement"])
t("offer-architecture", "Offer Architecture", "05", "pricing-strategist", ["packaging-analyst"], ["packaging-options", "pricing-rationale"])

t("gtm-plan", "GTM Plan", "06", "gtm-strategist", ["channel-planner", "campaign-architect"],
  ["objectives-success-criteria", "icp-definition", "positioning-statement", "messaging-house", "offer-architecture"])
t("channel-strategy", "Channel Strategy", "06", "channel-planner", [], ["gtm-plan", "buyer-journey", "persona-profiles"])
t("campaign-framework", "Campaign Framework", "06", "campaign-architect", [],
  ["gtm-plan", "channel-strategy", "messaging-house", "audience-specific-narratives"])
t("launch-tiering", "Launch Tiering", "06", "gtm-strategist", [], ["gtm-plan", "objectives-success-criteria"])
t("campaign-brief", "Campaign Brief", "06", "campaign-manager", ["campaign-architect"],
  ["campaign-framework", "channel-strategy", "messaging-house", "launch-tiering"])
t("social-media-plan", "Social Media Plan", "06", "social-media-marketing-manager", ["campaign-manager"],
  ["channel-strategy", "campaign-framework", "messaging-house", "persona-profiles"])
t("video-campaign-brief", "Video Campaign Brief", "06", "video-campaign-agent", ["campaign-manager"],
  ["campaign-framework", "channel-strategy", "messaging-house", "icp-definition"])
t("video-reel-concept", "Video Reel Concept", "06", "video-campaign-agent", [],
  ["video-campaign-brief", "positioning-statement", "messaging-house"])
t("video-reel-script", "Video Reel Script", "06", "video-campaign-agent", [],
  ["video-reel-concept", "video-campaign-brief", "messaging-house"])
t("storyboard-cut-down-plan", "Storyboard & Cut-Down Plan", "06", "video-campaign-agent", ["social-media-marketing-manager"],
  ["video-reel-script", "video-campaign-brief", "channel-strategy"])

t("competitive-battlecards", "Competitive Battlecards", "07", "battlecard-writer", ["competitive-intelligence-analyst"],
  ["competitor-profiles", "differentiation-matrix", "positioning-statement", "pricing-rationale"])
t("pitch-narrative", "Pitch Narrative", "07", "pitch-narrative-designer", [],
  ["messaging-house", "audience-specific-narratives", "value-proposition-framework", "gtm-plan"])
t("objection-handling-guide", "Objection Handling Guide", "07", "sales-enablement-agent", ["battlecard-writer"],
  ["competitive-battlecards", "pricing-rationale", "offer-architecture", "customer-insight-synthesis"])
t("discovery-questions", "Discovery Questions", "07", "sales-enablement-agent", [],
  ["persona-profiles", "buying-committee-map", "buyer-journey", "value-proposition-framework"])

t("launch-readiness-checklist", "Launch Readiness Checklist", "08", "readiness-assessor", ["launch-manager"],
  ["launch-tiering", "gtm-plan", "competitive-battlecards", "pitch-narrative", "objection-handling-guide", "discovery-questions"])
t("execution-timeline", "Execution Timeline", "08", "launch-manager", [],
  ["launch-tiering", "gtm-plan", "campaign-framework", "campaign-brief", "launch-readiness-checklist"])
t("internal-comms", "Internal Comms", "08", "communications-lead", [],
  ["messaging-house", "launch-tiering", "execution-timeline", "pitch-narrative"])
t("external-announcement-draft", "External Announcement Draft", "08", "communications-lead", [],
  ["messaging-house", "positioning-statement", "launch-tiering", "execution-timeline"])
t("content-calendar", "Content Calendar", "08", "social-media-marketing-manager", ["campaign-manager"],
  ["social-media-plan", "campaign-brief", "storyboard-cut-down-plan", "execution-timeline"])

t("kpi-framework", "KPI Framework", "09", "performance-analyst", ["adoption-insights-agent"],
  ["objectives-success-criteria", "gtm-plan", "channel-strategy", "launch-tiering"])
t("performance-dashboard-spec", "Performance Dashboard Spec", "09", "performance-analyst", ["adoption-insights-agent"], ["kpi-framework"])
t("experiment-plan", "Experiment Plan", "09", "experimentation-lead", [], ["kpi-framework", "campaign-framework", "messaging-house"])
t("campaign-tracker", "Campaign Tracker", "09", "campaign-tracker", ["campaign-manager", "social-media-marketing-manager", "video-campaign-agent"],
  ["campaign-brief", "video-campaign-brief", "content-calendar", "kpi-framework"])
t("results-readout", "Results Readout", "09", "performance-analyst", ["adoption-insights-agent", "experimentation-lead"],
  ["kpi-framework", "performance-dashboard-spec", "experiment-plan", "campaign-tracker", "execution-timeline"])

t("launch-retrospective", "Launch Retrospective", "10", "retrospective-facilitator", [],
  ["results-readout", "execution-timeline", "launch-readiness-checklist", "internal-comms", "external-announcement-draft"])
t("win-loss-synthesis", "Win/Loss Synthesis", "10", "win-loss-analyst", [],
  ["results-readout", "competitive-battlecards", "objection-handling-guide"])
t("messaging-refresh-recommendations", "Messaging Refresh Recommendations", "10", "knowledge-curator", ["win-loss-analyst"],
  ["messaging-house", "win-loss-synthesis", "results-readout", "launch-retrospective"])

ORDER = list(T.keys())
