from validation import *
class Lesson:
    def __init__(self,title,unit,teacher):
        self.title = title
        self.unit = unit
        self.teacher = teacher

    def save(self):
        print("save: ",self.title,self.unit,self.teacher)

    def get_title(self):
        return self._title

    def set_title(self,title):
        title_validator(title)
        self._title = title

    def get_unit(self):
        return self._unit

    def set_unit(self,unit):
        unit_validator(unit)
        self._unit = unit

    def get_teacher(self):
        return self._teacher

    def set_teacher(self,teacher):
        teacher_validator(teacher)
        self._teacher = teacher

    title = property(get_title, set_title)
    unit = property(get_unit, set_unit)
    teacher = property(get_teacher, set_teacher)
