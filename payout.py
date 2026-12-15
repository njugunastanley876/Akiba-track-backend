from contribution import Contribution


class Payout(Contribution):
    VALID_STATUSES = ("pending", "disbursed")

    def __init__(self, payout_id, member_id, group_id, amount, month, status="pending", date_paid=None):
        super().__init__(payout_id, member_id, group_id, amount, month, date_paid)
        self.payout_id = payout_id
        self.status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        cleaned = str(value).strip().lower()
        if cleaned not in self.VALID_STATUSES:
            raise ValueError(
                f"Status must be one of: {', '.join(self.VALID_STATUSES)}.")
        self._status = cleaned

    def mark_disbursed(self):
        self.status = "disbursed"

    def to_dict(self):
        return {
            "payout_id": self.payout_id,
            "member_id": self.member_id,
            "group_id": self.group_id,
            "amount": self.amount,
            "month": self.month,
            "status": self.status,
            "date_paid": self.date_paid,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            payout_id=data["payout_id"],
            member_id=data["member_id"],
            group_id=data["group_id"],
            amount=data["amount"],
            month=data["month"],
            status=data.get("status", "pending"),
            date_paid=data.get("date_paid"),
        )

    def _str_(self):
        return f"[{self.payout_id}] Payout to Member {self.member_id} (Group {self.group_id}): KES {self.amount:,.2f} - {self.status.upper()}"
