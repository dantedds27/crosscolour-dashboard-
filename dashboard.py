
from azure.identity import AzureCliCredential
from azure.mgmt.resource import ResourceManagementClient
from datetime import datetime

SUBSCRIPTION_ID = "5c0a4f6a-818f-4a50-9b90-45b304ee468d"

BLUE = "\033[96m"
PINK = "\033[95m"
YELLOW = "\033[93m"
GREEN = "\033[32m"
RESET = "\033[0m"
BOLD = "\033[1m"

def get_client():
    credential = AzureCliCredential()
    return ResourceManagementClient(credential, SUBSCRIPTION_ID)

def print_header():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{BOLD}{BLUE}Azure Resource Dashboard{RESET} - {YELLOW}{now}{RESET}\n")
    print(f"{BOLD}{GREEN}Subscription ID:{RESET} {SUBSCRIPTION_ID}\n")
    print(f"    Generated:  {now}\n")
    print(f"{BOLD}{'='*55}{RESET}\n")

def get_resource_groups(client):
    print(f"{BOLD}{PINK}Resource Groups:{RESET}\n")
    print("-" * 40)
    groups = list(client.resource_groups.list())
    if not groups:
        print("No resource groups found.")
        return groups
    for g in groups:
        print(f"{GREEN}Name:{RESET} {g.name}")
        print(f"    Location: {g.location}")
        print(f"    ID:       {g.id}\n")
    print()
    return groups


def get_resources(client):
    print(f"{BOLD}{PINK}Resources:{RESET}\n")
    print("-" * 40)
    resources = list(client.resources.list())
    if not resources:
        print("No resources found.")
        return resources
    for r in resources:
        print(f"{GREEN}Name:{RESET} {r.name}")
        print(f"    Type:     {r.type}")
        print(f"    Location: {r.location}")
        print(f"    ID:       {r.id}\n")
    return resources


def save_report(resource_groups, resources):
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"azure_resource_report_{now}.txt"
    with open(filename, "w") as f:
        f.write(f"Azure Resource Dashboard Report - {now}\n")
        f.write(f"Subscription ID: {SUBSCRIPTION_ID}\n")
        f.write("="*60 + "\n\n")
        f.write("Resource Groups:\n")
        f.write("-"*40 + "\n")
        for g in resource_groups:
            f.write(f"Name: {g.name}\n")
            f.write(f"    Location: {g.location}\n")
            f.write(f"    ID:       {g.id}\n\n")
        f.write("\nResources:\n")
        f.write("-"*40 + "\n")
        for r in resources:
            f.write(f"Name: {r.name}\n")
            f.write(f"    Type:     {r.type}\n")
            f.write(f"    Location: {r.location}\n")
            f.write(f"    ID:       {r.id}\n\n")
    print(f"{GREEN}Report saved to {filename}{RESET}")


def print_summary(resource_groups, resources):
    print(f"{BOLD}{PINK}Summary:{RESET}\n")
    print(f"Total Resource Groups: {len(resource_groups)}")
    print(f"Total Resources: {len(resources)}")
    print(f"Unique Resource Types: {len(set(r.type for r in resources))}")
    if resources:
        most_common = max(set(r.type for r in resources), key=lambda t: sum(1 for r in resources if r.type == t))
    else:
        most_common = "N/A"
    print(f"Most Common Resource Type: {most_common}")
    print("Resources by Location:")
    location_counts = {}
    for r in resources:
        location_counts[r.location] = location_counts.get(r.location, 0) + 1
    for loc, count in location_counts.items():
        print(f"    {loc}: {count} resources")
    print(f"{BOLD}{'='*55}{RESET}\n")

def main():
    print_header()
    client = get_client()
    resource_groups = get_resource_groups(client)
    resources = get_resources(client)
    print_summary(resource_groups, resources)
    save_report(resource_groups, resources)

if __name__ == "__main__":
    main()
