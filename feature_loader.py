def load_features_for_org(org_type):
    """
    Maps org type to correct feature file
    """

    org_type = org_type.lower()

    if "developer" in org_type:
        file_name = "DeveloperOrg.txt"
    elif "enterprise" in org_type:
        file_name = "EnterpriseOrg.txt"
    elif "unlimited" in org_type:
        file_name = "UnlimitedOrg.txt"
    else:
        file_name = "DeveloperOrg.txt"  # fallback

    capabilities = []

    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            if "-" in line:
                capability, description = line.split("-", 1)
            else:
                capability, description = line, ""

            capabilities.append({
                "Capability Name": capability.strip(),
                "Description": description.strip()
            })

    return capabilities
