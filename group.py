class group:
    def_init_(self, group_id, name, monthly_target, member_ids=None):
    self.group_id = group_id
    self.name = Name:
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

       @propertydef monthly_target(self):
       return self._monthly_target

    @monthly_target.setter
    def monthly_target(self, value):
       if float(value) <= 0:
          raise ValueError("monthly target must be more than zero")          
       self.monthly-target = float(value)