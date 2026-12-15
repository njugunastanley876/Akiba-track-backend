from datetime import date


class Contribution:
    def __init__(self, contribution_id, member_id, group_id, amount, month, date_paid=None):
        self.contribution_id = contribution_id
        self.member_id = member_id
        self.group_id = group_id
        self.amount = amount
        self.month = month
        self.date_paid = date_paid or str(date.today())

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        if float(value) <= 0:
            raise ValueError("Amount must be greater than zero.")
        self._amount = float(value)

    @property
    def month(self):
        return self._month

    @month.setter
    def month(self, value):
        if not value or not str(value).strip():
            raise ValueError("Contribution month cannot be empty.")
        self._month = str(value).strip()

    def to_dict(self):
        return {
            "contribution_id": self.contribution_id,
            "member_id": self.member_id,
            "group_id": self.group_id,
            "amount": self.amount,
            "month": self.month,
            "date_paid": self.date_paid,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            contribution_id=data["contribution_id"],
            member_id=data["member_id"],
            group_id=data["group_id"],
            amount=data["amount"],
            month=data["month"],
            date_paid=data.get("date_paid"),
        )

    def __str__(self):
        return f"[{self.contribution_id}] Member {self.member_id} -> Group {self.group_id}: KES {self.amount:,.2f} ({self.month})"
