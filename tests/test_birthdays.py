from lib.birthdays import *
import pytest

"""
Given a name and dob,
add_birthday method adds dictionary with name and dob to self.birthdays
"""
def test_add_birthday_stores_birthday():
    myBirthdayCalendar = BirthdayCalendar()
    myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
    assert myBirthdayCalendar.birthdays == [{"name": "Udaya", "dob": "1987-10-25"}]

"""
Given a name and a new dob,
if name exists in self.birthdays
update_dob will change the dob stored within the dictionary that contains name
"""
def test_update_dob_given_existing_name():
    myBirthdayCalendar = BirthdayCalendar()
    myBirthdayCalendar.add_birthday("Udaya", "1987-10-23")
    myBirthdayCalendar.update_dob("Udaya", "1987-10-25")
    assert myBirthdayCalendar.birthdays == [{"name": "Udaya", "dob": "1987-10-25"}]

"""
Given a name and a dob,
if name doesn't exist in self.birthdays
update_dob will return an Exception
"""
def test_update_dob_name_not_found_throws_exception():
    myBirthdayCalendar = BirthdayCalendar()
    with pytest.raises(Exception) as e:
        myBirthdayCalendar.update_dob("Udaya", "1987-10-25")
    assert str(e.value) == "Birthday not stored"

"""
Given a new and existing name,
if existing name exists in self.birthdays
update_name will change the name stored within the dictionary that contains the existing name
"""
def test_update_name_given_existing_name():
    myBirthdayCalendar = BirthdayCalendar()
    myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
    myBirthdayCalendar.update_name("Udaya", "Uday")
    assert myBirthdayCalendar.birthdays == [{"name": "Uday", "dob": "1987-10-25"}]

"""When two names have been added to self.birthdays
calling the birthday_reminder method
returns a formatted list of names and respective birthdays
"""
def test_when_multiple_names_added_birthday_reminder_returns_names_and_birthdays():
    myBirthdayCalendar = BirthdayCalendar()
    myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
    myBirthdayCalendar.add_birthday("Eloise", "1997-12-10")
    assert myBirthdayCalendar.birthday_reminder() == "Udaya: 1987-10-25\nEloise: 1997-12-10"
"""
"""
def test_calculate_age_given_existing_name_returns_age():
    myBirthdayCalendar = BirthdayCalendar()
    myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
    assert myBirthdayCalendar.calculate_age("Udaya") == 37

