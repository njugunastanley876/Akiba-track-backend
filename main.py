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