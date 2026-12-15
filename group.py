class Group:
    def __init__(self, group_id, name, monthly_target, member_ids=None):
        self.group_id = group_id
        self.name = name
        self.monthly_target = monthly_target
        self.member_ids = list(member_ids) if member_ids else []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Group name not filled")
        self._name = value.strip()

    @property
    def monthly_target(self):
        return self._monthly_target

    @monthly_target.setter
    def monthly_target(self, value):
        if float(value) <= 0:
            raise ValueError("monthly target must be more than zero")
        self._monthly_target = float(value)

    def add_members(self, member_id):
        if member_id not in self.member_ids:
            self.member_ids.append(member_id)

    def to_dict(self):
        return {
            "group_id": self.group_id,
            "name": self.name,
            "monthly_target": self.monthly_target,
            "member_ids": self.member_ids,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            group_id=data["group_id"],
            name=data["name"],
            monthly_target=data["monthly_target"],
            member_ids=data.get("member_ids", []),
        )


def __str__(self):
    return f"[{self.group_id}]  {self.name} - Target:kes {self.monthly_target:,.2f}  ({len(self.members_ids)} members)"
