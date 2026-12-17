class Member:
    def __init__(self, member_id, name, phone, group_ids=None):
        self.member_id = member_id
        self.name = name
        self.phone = phone
        self.group_ids = list(group_ids) if group_ids else []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Member empty.")
        self._name = value.strip()

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        cleaned = str(value).strip()
        if len(cleaned) < 10:
            raise ValueError("Phone number must be at least 10 numbers.")
        self._phone = cleaned

    def join_group(self, group_id):
        if group_id not in self.group_ids:
            self.group_ids.append(group_id)

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "phone": self.phone,
            "group_ids": self.group_ids,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            member_id=data["member_id"],
            name=data["name"],
            phone=data["phone"],
            group_ids=data.get("group_ids", []),
        )

    def _str_(self):
        return f"[{self.member_id}] {self.name} ({self.phone}) - Groups: {len(self.group_ids)}"
