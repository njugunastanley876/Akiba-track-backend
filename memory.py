class Member:
    def _init_(self, member_id, name, phone, group_ids=None):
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