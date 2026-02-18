import os
import pandas as pd
from salesforce import SalesforceConnector
from feature_loader import load_features_for_org
from llm_engine import generate_ai_recommendations


def evaluate_capability(capability_name, metadata):
    name = capability_name.lower()

    object_counts = metadata.get("object_record_counts", {})
    flows = metadata.get("flows", {})
    apex_classes = metadata.get("apex_classes", [])
    service_channels = metadata.get("service_channels", [])

    # Core checks
    if "case" in name:
        return "YES" if object_counts.get("Case", 0) > 0 else "NO"

    if "knowledge" in name:
        return "YES" if object_counts.get("KnowledgeArticleVersion", 0) > 0 else "NO"

    if "entitlement" in name or "sla" in name:
        return "YES" if object_counts.get("Entitlement", 0) > 0 else "NO"

    if "work order" in name:
        return "YES" if object_counts.get("WorkOrder", 0) > 0 else "NO"

    if "asset" in name:
        return "YES" if object_counts.get("Asset", 0) > 0 else "NO"

    if "flow" in name:
        return "YES" if flows.get("total", 0) > 0 else "NO"

    if "apex" in name:
        return "YES" if len(apex_classes) > 0 else "NO"

    if "omni" in name or "routing" in name:
        return "YES" if len(service_channels) > 0 else "NO"

    if "report" in name:
        return "YES" if object_counts.get("Report", 0) > 0 else "NO"

    if "dashboard" in name:
        return "YES" if object_counts.get("Dashboard", 0) > 0 else "NO"

    # -----------------------------
    # Missing Developer Org checks
    # -----------------------------

    if "assignment" in name:
        return "YES" if object_counts.get("AssignmentRule", 0) > 0 else "NO"

    if "escalation" in name:
        return "YES" if object_counts.get("EscalationRule", 0) > 0 else "NO"

    if "auto response" in name:
        return "YES" if object_counts.get("AutoResponseRule", 0) > 0 else "NO"

    if "macro" in name:
        return "YES" if object_counts.get("Macro", 0) > 0 else "NO"

    if "quick text" in name:
        return "YES" if object_counts.get("QuickText", 0) > 0 else "NO"

    if "queue" in name:
        return "YES" if object_counts.get("Group", 0) > 0 else "NO"

    if "milestone" in name:
        return "YES" if object_counts.get("MilestoneType", 0) > 0 else "NO"

    if "service contract" in name:
        return "YES" if object_counts.get("ServiceContract", 0) > 0 else "NO"

    if "appointment" in name:
        return "YES" if object_counts.get("ServiceAppointment", 0) > 0 else "NO"

    if "permission set" in name:
        return "YES" if object_counts.get("PermissionSet", 0) > 0 else "NO"

    if "profile" in name:
        return "YES" if object_counts.get("Profile", 0) > 0 else "NO"

    if "community" in name:
        return "YES" if object_counts.get("Network", 0) > 0 else "NO"

    if "survey" in name:
        return "YES" if object_counts.get("Survey", 0) > 0 else "NO"

    if "messaging" in name:
        return "YES" if object_counts.get("MessagingChannel", 0) > 0 else "NO"

    if "email" in name:
        return "YES" if object_counts.get("EmailServices", 0) > 0 else "NO"

    if "chat" in name:
        return "YES" if object_counts.get("LiveChatTranscript", 0) > 0 else "NO"

    return "NO"


def generate_excel(capabilities, metadata, output_path):
    rows = []
    capability_results = {}

    for cap in capabilities:
        status = evaluate_capability(cap["Capability Name"], metadata)

        capability_results[cap["Capability Name"]] = status

        rows.append({
            "Capability Name": cap["Capability Name"],
            "Used OR NOT (YES/NO)": status
        })

    df = pd.DataFrame(rows)

    os.makedirs("output", exist_ok=True)
    df.to_excel(output_path, index=False)

    print(f"Excel generated: {output_path}")

    return capability_results


def main():
    output_path = "output/AI_Service_Cloud_Capability_Report.xlsx"

    print("Connecting to Salesforce...")
    sf = SalesforceConnector()

    print("Fetching metadata...")
    metadata = sf.fetch_metadata()

    org_type = metadata.get("org_type", "Developer")
    print(f"Detected Org Type: {org_type}")

    print("Loading features...")
    capabilities = load_features_for_org(org_type)

    print("Generating Excel...")
    capability_results = generate_excel(
        capabilities, metadata, output_path
    )

    print("Sending data to Cohere LLM...")
    ai_report = generate_ai_recommendations(capability_results)

    print("\n=== AI Productivity Report ===\n")
    print(ai_report)


if __name__ == "__main__":
    main()
