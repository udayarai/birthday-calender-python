from datetime import datetime, date

class BirthdayCalendar():

    def __init__(self):
        self.birthdays = []

    def add_birthday(self, name, dob):
        self.birthdays.append({"name": name, "dob": dob})

    def update_dob(self, name, new_dob):
        name_found = False
        for person in self.birthdays:
            if person["name"] == name:
                person["dob"] = new_dob
                name_found = True
        if not name_found:
            raise Exception("Birthday not stored")
        

    def update_name(self, old_name, new_name):
        name_found = False
        for person in self.birthdays:
            if person["name"] == old_name:
                person["name"] = new_name
                name_found = True
        if not name_found:
            raise Exception("Name not found")

    def birthday_reminder(self):
        person_list = []
        for person in self.birthdays:
            format_birthday = f"{person['name']}: {person['dob']}"
            person_list.append(format_birthday)
        return "\n".join(person_list)

    def calculate_age(self, name):
        for person in self.birthdays:
            if person["name"] == name:
                person_dob = person["dob"]
                person_dob_obj = datetime.strptime(person_dob, "%Y-%m-%d").date()
                current_date = date.today()
                had_birthday_this_year = (person_dob_obj.month, person_dob_obj.day) <= (current_date.month, current_date.day)
                if had_birthday_this_year:
                    age = current_date.year - person_dob_obj.year
                else:
                    age = current_date.year - person_dob_obj.year - 1
                return age