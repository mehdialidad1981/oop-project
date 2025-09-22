from validation import *
class Product:
    def __init__(self,name,brand,price,expiry_date):
        self.name = name
        self.brand = brand
        self.price = price
        self.expiry_date = expiry_date

    def save(self):
        print("save: ",self.name,self.brand,self.price,self.expiry_date)

    def get_name(self):
        return self._name

    def set_name(self,name):
        name_validator(name)
        self._name = name

    def get_brand(self):
        return self._brand

    def set_brand(self,brand):
        brand_validator(brand)
        self._brand = brand

    def get_price(self):
        return self._price

    def set_price(self,price):
        price_validator(price)
        self._price = price

    def get_expiry_date(self):
        return self._expiry_date

    def set_expiry_date(self,expiry_date):
        date_validator(expiry_date)
        self._expiry_date = expiry_date

    name = property(get_name, set_name)
    brand = property(get_brand, set_brand)
    price = property(get_price, set_price)
    expiry_date = property(get_expiry_date, set_expiry_date)
