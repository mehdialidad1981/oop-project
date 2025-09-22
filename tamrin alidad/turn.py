from validation import*
class Turn:
    def __init__(self,number,doctor,date_of_visit,visiting_hours,price):
        self.number = number
        self.doctor = doctor
        self.date_of_visit = date_of_visit
        self.visiting_hours = visiting_hours
        self.price = price

    def save(self):
        print("save: ",self.number,self.doctor,self.date_of_visit,self.visiting_hours,self.price)

    def get_number(self):
        return self._number

    def set_number(self,number):
        number_validator(number)
        self._number = number

    def get_doctor(self):
        return self._doctor

    def set_doctor(self,doctor):
        doctor_validator(doctor)
        self._doctor = doctor

    def get_date_of_visit(self):
        return self._date_of_visit
#تعریف تابع
    def set_date_of_visit(self,date_of_visit):
        date_validator(date_of_visit)
        self._date_of_visit = date_of_visit

    def get_visiting_hours(self):
        return self._visiting_hours

    def set_visiting_hours(self,visiting_hours):
        visiting_hours_validator(visiting_hours)
        self._visiting_hours = visiting_hours

    def get_price(self):
        return self._price

    def set_price(self,price):
        price_validator(price)
        self._price = price

    number = property(get_number, set_number)
    doctor = property(get_doctor, set_doctor)
    date_of_visit = property(get_date_of_visit, set_date_of_visit)
    visiting_hours = property(get_visiting_hours, set_visiting_hours)
    price = property(get_price, set_price)
