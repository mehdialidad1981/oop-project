from validation import *
class Home:
    def __init__(self,area,place,floor,year_of_manufacture):
        self.area = area
        self.place = place
        self.floor = floor
        self.year_of_manufacture = year_of_manufacture

    def save(self):
        print("save: ",self.area,self.place,self.floor,self.year_of_manufacture)


    def get_area(self):
        return self._area

    def set_area(self,area):
        area_validator(area)
        self._area = area

    def get_place(self):
        return self._place

    def set_place(self,place):
        place_validator(place)
        self._place = place

    def get_floor(self):
        return self._floor

    def set_floor(self,floor):
        floor_validator(floor)
        self._floor = floor

    def get_year_of_manufacture(self):
        return self._year_of_manufacture

    def set_year_of_manufacture(self,year_of_manufacture):
        year_of_manufacturer_validator(year_of_manufacture)
        self._year_of_manufacture = year_of_manufacture

    area = property(get_area, set_area)
    place = property(get_place, set_place)
    floor = property(get_floor, set_floor)
    year_of_manufacturer = property(get_year_of_manufacture, set_year_of_manufacture)