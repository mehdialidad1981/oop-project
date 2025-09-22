from validation import*
class SimCard:
    def __init__(self,number,title,operator):
        self.number = number
        self.title = title
        self.operator = operator

    def save(self):
        print("save: ",self.number,self.title,self.operator)


    def get_number(self):
        return self._number

    def set_number(self, number):
        number_validator(number)
        self._number = number

    def get_title(self):
        return self._title

    def set_title(self, title):
        title_validator(title)
        self._title = title

    def get_operator(self):
        return self._operator

    def set_operator(self, operator):
        operator_validator(operator)
        self._operator = operator


    name = property(get_number, set_number)
    title = property(get_title, set_title)
    operator = property(get_operator, set_operator)


