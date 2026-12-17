# Akiba Track (CLI)

*Akiba Track* is a Python command-line application designed to help local savings groups (chamas) manage their members, group memberships, monthly contributions, and payouts. All records are stored persistently in a local data.json file so data is preserved between sessions.

---

## Project Structure

The project uses a modular Object-Oriented Programming (OOP) architecture split across five Python files:

- *group.py* — Defines the Group model (savings group details, monthly targets, and member IDs).
- *member.py* — Defines the Member model (member details, phone validation, and group IDs).
- *contribution.py* — Defines the Contribution model (individual contribution records and validation).
- *payout.py* — Defines the Payout model, which inherits from Contribution and adds payout status tracking.
- *main.py* — Runs the interactive terminal CLI menu and handles loading/saving objects to data.json.

---

## Object-Oriented Design & Data Relationships

### 1. One-to-Many Relationships (1 : N)
A *one-to-many* relationship means *one* parent entity can be linked to *many* child records, while each individual child record belongs to *only one* parent.

In *Akiba Track*, this is implemented in two places:
- *One Member → Many Contributions & Payouts*
- *One Group → Many Contributions & Payouts*

*Where it lives in the code:*
- *contribution.py & payout.py*: Every Contribution (and Payout) stores a single self.member_id and a single self.group_id pointing back to the member and group it belongs to.
- *main.py*:
  - record_contribution(data) creates multiple Contribution instances tied to the same member_id and group_id and appends them to data["contributions"].
  - record_payout(data) creates Payout instances tied to a single member_id and group_id and appends them to data["payouts"].

---

### 2. Many-to-Many Relationships (M : N)
A *many-to-many* relationship means *both sides* can hold multiple links to each other at the same time:
- *One Member* can join *many Groups*.
- *One Group* can contain *many Members*.

*Where it lives in the code:*
- *member.py*: Each Member instance maintains a self.group_ids list storing all groups the member belongs to, updated via the join_group(group_id) method.
- *group.py*: Each Group instance maintains a self.member_ids list storing all members registered in that group, updated via the add_member(member_id) method.
- *main.py*: Inside assign_member_to_group(data) (Menu Option 5), both sides are updated together so the relationship stays synchronized:
  ```python
  member.join_group(group.group_id)
  group.add_member(member.member_id)