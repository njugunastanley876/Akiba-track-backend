from contribution import Contribution


class Payout(Contribution):
    VALID_STATUSES = ("pending", "disbursed")

    def _init_(self, payout_id, member_id, group_id, amount, month, status="pending", date_paid=None):
        super()._init_(payout_id, member_id, group_id, amount, month, date_paid)
        self.payout_id = payout_id
        self.status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        cleaned = str(value).strip().lower()
        if cleaned not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.VALID_STATUSES)}.")
        self._status = cleaned