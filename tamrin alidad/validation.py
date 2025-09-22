from datetime import datetime
import re

def area_validator(area):
    return re.match('^[0-9]{2-7}$', area) is not None

def place_validator(place):
    return re.match('^[a-zA-Z]{3,30}$', place) is not None

def floor_validator(floor):
    return re.match('^[0-9]{1-2}$', floor) is not None

def year_of_manufacturer_validator(year):
    return datetime.strptime(year, "%Y").date()

def name_validator(name):
    if not re.match(r"^[a-zA-Z\s]{3,30}$", name):
        raise ValueError("Invalid Name !!!")

def family_validator(family):
    if not re.match(r"^[a-zA-Z\s]{3,30}$", family):
        raise ValueError("Invalid Family !!!")

def national_id_validator(national_id):
    return re.match('^[0-9]{1-10}$', national_id) is not None

def date_validator(berth_date):
    return datetime.strptime(berth_date, "%Y-%m-%d").date()

def address_validator(address):
    return re.match('^[a-zA-Z]{3,30}$', address) is not None

def title_validator(title):
    return re.match('^[a-zA-Z]{3,30}$', title) is not None

def unit_validator(unit):
    return re.match('^[0-9]{1-2}$', unit) is not None

def teacher_validator(teacher):
    return re.match('^[a-zA-Z]{3,30}$', teacher) is not None

def number_validator(number):
    return re.match('^[0-9]{1-11}$', number) is not None

def operator_validator(operator):
    return re.match('^[a-zA-Z]{3,30}$', operator) is not None

def brand_validator(brand):
    return re.match('^[a-zA-Z]{3,30}$', brand) is not None

def price_validator(price):
    return re.match('^[0-9]{2-30}$', price) is not None

def expry_date_validator(expry_date):
    return datetime.strptime(expry_date, "%Y-%m-%d").date()

def doctor_validator(doctor):
    return re.match('^[a-zA-Z]{3,30}$', doctor) is not None

def date_of_visite_validator(date):
    return datetime.strptime(date, "%Y-%m-%d").date()

def visiting_hours_validator(visiting_hours):
    return datetime.strptime(visiting_hours, "%H:%M").time()
