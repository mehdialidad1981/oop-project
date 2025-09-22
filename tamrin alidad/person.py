from validation import *

class Person:
    def __init__(self,name,family,national_id,birth_date,address):
        self.name = name
        self.family = family
        self.national_id = national_id
        self.birth_date = birth_date
        self.address = address

    def save(self):
        print("save",self.name,self.family,self.national_id,self.birth_date,self.address)

    def get_name(self):
        return self._name

    def set_name(self,name):
        name_validator(name)
        self._name = name

    def get_family(self):
        return self._family

    def set_family(self,family):
        family_validator(family)
        self._family = family

    def get_national_id(self):
        return self._national_id

    def set_national_id(self,national_id):
        national_id_validator(national_id)
        self._national_id = national_id

    def get_birth_date(self):
        return self._birth_date

    def set_birth_date(self, birth_date):
        date_validator(birth_date)
        self._birth_date = birth_date

    def get_address(self):
        return self._address

    def set_address(self, address):
        address_validator(address)
        self._address = address

    name = property(get_name, set_name)
    family = property(get_family, set_family)
    national_id = property(get_national_id, set_national_id)
    birth_date = property(get_birth_date, set_birth_date)
    address = property(get_address, set_address)





























































