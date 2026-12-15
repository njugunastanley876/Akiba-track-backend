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