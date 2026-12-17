from rich.console import Console
from rich.table import Table

console = Console()
import json
import os

from group import Group
from member import Member
from contribution import Contribution
from payout import Payout

DATA_FILE = "data.json"


def load_data(filepath=DATA_FILE):
    if not os.path.exists(filepath):
        return {
            "groups": [],
            "members": [],
            "contributions": [],
            "payouts": [],
        }

    with open(filepath, "r", encoding="utf-8") as file:
        raw = json.load(file)

    return {
        "groups": [Group.from_dict(item) for item in raw.get("groups", [])],
        "members": [Member.from_dict(item) for item in raw.get("members", [])],
        "contributions": [Contribution.from_dict(item) for item in raw.get("contributions", [])],
        "payouts": [Payout.from_dict(item) for item in raw.get("payouts", [])],
    }


def save_data(data, filepath=DATA_FILE):
    payload = {
        "groups": [g.to_dict() for g in data["groups"]],
        "members": [m.to_dict() for m in data["members"]],
        "contributions": [c.to_dict() for c in data["contributions"]],
        "payouts": [p.to_dict() for p in data["payouts"]],
    }
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2)


def next_id(prefix, items, attr):
    return f"{prefix}{len(items) + 1:03d}"


def find_by_id(items, attr, target_id):
    for item in items:
        if getattr(item, attr) == target_id:
            return item
    return None


def create_group(data):
    name = input("Enter group name: ").strip()
    target = float(input("Enter monthly contribution target (KES): ").strip())
    gid = next_id("GRP-", data["groups"], "group_id")
    group = Group(gid, name, target)
    data["groups"].append(group)
    save_data(data)
    print(f"Created group: {group}")


def list_groups(data):
    if not data["groups"]:
        print("No groups found.")
        return
    print("\n--- Savings Groups ---")
    for group in data["groups"]:
        print(group)


def register_member(data):
    name = input("Enter member full name: ").strip()
    phone = input("Enter member phone number: ").strip()
    mid = next_id("MEM-", data["members"], "member_id")
    member = Member(mid, name, phone)
    data["members"].append(member)
    save_data(data)
    print(f"Registered member: {member}")


def list_members(data):
    if not data["members"]:
        print("No members found.")
        return
    print("\n--- Members ---")
    for member in data["members"]:
        print(member)


def assign_member_to_group(data):
    list_members(data)
    mid = input("Enter Member ID (e.g. MEM-001): ").strip()
    member = find_by_id(data["members"], "member_id", mid)
    if not member:
        print("Member not found")
        return

    list_groups(data)
    gid = input("Enter Group ID (e.g. GRP-001): ").strip()
    group = find_by_id(data["groups"], "group_id", gid)
    if not group:
        print("Group not found")
        return

    member.join_group(group.group_id)
    group.add_member(member.member_id)
    save_data(data)
    print(f"Assigned {member.name} to {group.name}.")


def record_contribution(data):
    mid = input("Enter Member ID (e.g. MEM-001): ").strip()
    if not find_by_id(data["members"], "member_id", mid):
        print("Member not found.")
        return

    gid = input("Enter Group ID (e.g. GRP-001): ").strip()
    if not find_by_id(data["groups"], "group_id", gid):
        print("Group not found.")
        return

    amount = float(input("Enter contribution amount (KES): ").strip())
    month = input("Enter month (e.g. December 2026): ").strip()
    cid = next_id("CON-", data["contributions"], "contribution_id")
    contribution = Contribution(cid, mid, gid, amount, month)
    data["contributions"].append(contribution)
    save_data(data)
    print(f"Recorded contribution: {contribution}")


def list_contributions(data):
    if not data["contributions"]:
        print("No contributions recorded yet.")
        return
    print("\n--- Contributions ---")
    for item in data["contributions"]:
        print(item)


def record_payout(data):
    mid = input("Enter recipient Member ID (e.g. MEM-001): ").strip()
    if not find_by_id(data["members"], "member_id", mid):
        print("Member not found.")
        return

    gid = input("Enter Group ID (e.g. GRP-001): ").strip()
    if not find_by_id(data["groups"], "group_id", gid):
        print("Group not found.")
        return

    amount = float(input("Enter payout amount (KES): ").strip())
    month = input("Enter month (e.g. December 2026): ").strip()
    pid = next_id("PAY-", data["payouts"], "payout_id")
    payout = Payout(pid, mid, gid, amount, month, status="pending")
    data["payouts"].append(payout)
    save_data(data)
    print(f"Created payout: {payout}")


def disburse_payout(data):
    pid = input("Enter Payout ID to mark disbursed (e.g. PAY-001): ").strip()
    payout = find_by_id(data["payouts"], "payout_id", pid)
    if not payout:
        print("Payout not found.")
        return
    payout.mark_disbursed()
    save_data(data)
    print(f"Updated payout: {payout}")


def list_payouts(data):
    if not data["payouts"]:
        print("No payouts recorded yet.")
        return
    print("\n--- Payouts ---")
    for item in data["payouts"]:
        print(item)


def show_summary(data):
    total_contrib = sum(c.amount for c in data["contributions"])
    total_payouts = sum(p.amount for p in data["payouts"])
    balance = total_contrib - total_payouts
    print("\n=== Akiba Track Summary ===")
    print(f"Groups:        {len(data['groups'])}")
    print(f"Members:       {len(data['members'])}")
    print(
        f"Contributions: KES {total_contrib:,.2f} ({len(data['contributions'])} records)")
    print(
        f"Payouts:       KES {total_payouts:,.2f} ({len(data['payouts'])} records)")
    print(f"Net Balance:   KES {balance:,.2f}")


def print_menu():
    print("\n=== Akiba Track CLI ===")
    print("1. Create Group")
    print("2. List Groups")
    print("3. Register Member")
    print("4. List Members")
    print("5. Assign Member to Group")
    print("6. Record Contribution")
    print("7. List Contributions")
    print("8. Create Payout")
    print("9. Mark Payout Disbursed")
    print("10. List Payouts")
    print("11. View Summary")
    print("0. Exit")


def run_cli():
    data = load_data()
    while True:
        print_menu()
        choice = input("Select an option: ").strip()
        try:
            if choice == "1":
                create_group(data)
            elif choice == "2":
                list_groups(data)
            elif choice == "3":
                register_member(data)
            elif choice == "4":
                list_members(data)
            elif choice == "5":
                assign_member_to_group(data)
            elif choice == "6":
                record_contribution(data)
            elif choice == "7":
                list_contributions(data)
            elif choice == "8":
                record_payout(data)
            elif choice == "9":
                disburse_payout(data)
            elif choice == "10":
                list_payouts(data)
            elif choice == "11":
                show_summary(data)
            elif choice == "0":
                save_data(data)
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")
        except ValueError as err:
            print(f"Validation error: {err}")


if __name__ == "__main__":
    run_cli()
