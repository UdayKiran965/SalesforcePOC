import os
from dotenv import load_dotenv
from simple_salesforce import Salesforce

load_dotenv()


class SalesforceConnector:

    def __init__(self):
        self.sf = Salesforce(
            username=os.getenv("SF_USERNAME"),
            password=os.getenv("SF_PASSWORD"),
            security_token=os.getenv("SF_SECURITY_TOKEN"),
            domain=os.getenv("SF_DOMAIN", "login")
        )

    def fetch_metadata(self):
        metadata = {}

        # Org info
        org = self.sf.query(
            "SELECT Id, OrganizationType FROM Organization LIMIT 1"
        )
        metadata["org_id"] = org["records"][0]["Id"]
        metadata["org_type"] = org["records"][0]["OrganizationType"]

        # Object counts
        metadata["object_record_counts"] = {}
        objects_to_check = [

    # Core Case Management
    "Case",
    "AssignmentRule",
    "EscalationRule",
    "AutoResponseRule",

    # Queues & Routing
    "Group",                 # Case Queues
    "ServiceChannel",        # Omni-channel
    "PresenceConfig",
    "Skill",
    "SkillRequirement",

    # Knowledge
    "KnowledgeArticleVersion",

    # Communication Channels
    "EmailServices",         # Email-to-Case
    "WebToCaseSettings",     # Web-to-Case
    "LiveChatTranscript",    # Live Chat

    # Productivity
    "Macro",
    "QuickText",

    # Service Agreements
    "Entitlement",           # SLAs
    "MilestoneType",
    "ServiceContract",

    # Field Service
    "WorkOrder",
    "ServiceAppointment",
    "Asset",

    # Analytics
    "Report",
    "Dashboard",

    # Automation
    "Flow",
    "ApexTrigger",

    # Security
    "PermissionSet",
    "Profile",

    # Communities
    "Network",               # Customer/Partner Community

    # Surveys
    "Survey",
    "SurveyInvitation",

    # Social / Messaging
    "MessagingChannel",

]



        # for obj in objects_to_check:
        #     try:
        #         result = self.sf.query(f"SELECT COUNT() FROM {obj}")
        #         metadata["object_record_counts"][obj] = result["totalSize"]
        #     except:
        #         metadata["object_record_counts"][obj] = 0

        # # Flows
        # try:
        #     flows = self.sf.toolingexecute(
        #         "query/?q=SELECT+Id+FROM+Flow"
        #     )
        #     metadata["flows"] = {"total": len(flows["records"])}
        # except:
        #     metadata["flows"] = {"total": 0}

        # # Apex
        # try:
        #     apex = self.sf.toolingexecute(
        #         "query/?q=SELECT+Id+FROM+ApexClass"
        #     )
        #     metadata["apex_classes"] = apex["records"]
        # except:
        #     metadata["apex_classes"] = []

        # metadata["service_channels"] = []

        # return metadata
        #metadata["object_record_counts"] = {}

        # Optimized object existence check
        for obj in objects_to_check:
            try:
                result = self.sf.query(f"SELECT Id FROM {obj} LIMIT 1")
                metadata["object_record_counts"][obj] = (
                    1 if result["records"] else 0
                )
            except:
                metadata["object_record_counts"][obj] = -1  # Not available

        # Flows (Tooling API)
        try:
            flows = self.sf.toolingexecute(
                "query/?q=SELECT+Id+FROM+Flow"
            )
            metadata["flows"] = {"total": len(flows["records"])}
        except:
            metadata["flows"] = {"total": 0}

        # Apex Classes (Tooling API)
        try:
            apex = self.sf.toolingexecute(
                "query/?q=SELECT+Id+FROM+ApexClass"
            )
            metadata["apex_classes"] = apex["records"]
        except:
            metadata["apex_classes"] = []

        # Placeholder (for routing/omni logic if needed later)
        metadata["service_channels"] = []

        return metadata
