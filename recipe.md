# Birthday Calendar Class Design Recipe

## 1. Describe the Problem

As a user
So I don't forget the details
I want to keep a record of friends' names and birthdates

As a user
So I can make edits when I've got dates wrong
I want to be able to update a record by passing in a name and new date

As a user
So I can make edits when people change their name
I want to be able to update a record by passing in an old and a new name

As a user
So I can remember to send birthday cards at the right time
I want to be able to list friends whose birthdays are coming up soon and to whom I need to send a card

As a user
So I can buy age-appropriate birthday cards
I want to calculate the upcoming ages for friends with birthdays

## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

```python
# EXAMPLE

class BirthdayCalendar:

    def __init__(self):
        # Parameters:
        #   None
        # Side effects:
        #   Sets list of people's birthdays as empty property of the self object
        #       => self.birthdays = []
        pass

    def add_birthday(self, name, dob):
        # Parameters:
        #   name: string representing a name
        #   dob: string representing a dob
        # Returns:
        #   Nothing
        # Side-effects
        #   Saves the name and dob as dictionary within self.birthdays
        pass 

    def update_dob(self, name, new_dob):
        # Parameters:
        #   name: string representing a name
        #   new_dob: string representing the corrected dob
        # Returns:
        #   Nothing
        # Side-effects:
        #   Updates the dob for the name provided within self.birthdays
        pass

    def update_name(self, old_name, new_name)
        # Parameters:
        #   old_name: string representing existing name
        #   new_name: string representing the updated name
        # Returns:
        #   Nothing
        # Side-effects:
        #   Updates the name for the old name provided within self.birthdays
        pass

    def birthday_reminder(self):
        # Parameters:
        #   None
        # Returns:
        #   Formatted string containing a list of friends and birthdays 
        # Side-effects:
        #   None
        pass

    def calculate_age(self, name):
        # Parameters:
        #   name: string representing friend's name
        # Returns:
        #   Integer representing age
        # Side-effects:
        #   None
        pass



## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

"""
Given a name and dob,
add_birthday method adds dictionary with name and dob to self.birthdays
"""
myBirthdayCalendar = BirthdayCalendar()
myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
# myBirthdayCalendar.birthdays => [{"name": "Udaya", "dob": "1987-10-25"}]

"""
Given a name and a new dob,
if name exists in self.birthdays
update_dob will change the dob stored within the dictionary that contains name
"""
myBirthdayCalendar = BirthdayCalendar()
myBirthdayCalendar.add_birthday("Udaya", "1987-10-23")
myBirthdayCalendar.update_dob("Udaya", "1987-10-25")
# myBirthdayCalendar.birthdays => [{"name": "Udaya", "dob": "1987-10-25"}]

"""
Given a name and a dob,
if name doesn't exist in self.birthdays
update_dob will return an Exception
"""
myBirthdayCalendar = BirthdayCalendar()
myBirthdayCalendar.update_dob("Udaya", "1987-10-25")
# myBirthdayCalendar.birthdays => Exception("Udaya's birthday not stored")

"""
Given a new and existing name,
if existing name exists in self.birthdays
update_name will change the name stored within the dictionary that contains the existing name
"""
myBirthdayCalendar = BirthdayCalendar()
myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
myBirthdayCalendar.update_name("Udaya", "Uday")
# myBirthdayCalendar.birthdays => [{"name": "Uday", "dob": "1987-10-25"}]

"""When two names have been added to self.birthdays
calling the birthday_reminder method
returns a formatted list of names and respective birthdays
"""
myBirthdayCalendar = BirthdayCalendar()
myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
myBirthdayCalendar.add_birthday("Eloise", "1997-12-10")
# myBirthdayCalendar.birthday_reminder() => 
#   "Udaya: 1987-10-25
#    Eloise: 1997-12-10"
"""
"""
myBirthdayCalendar = BirthdayCalendar()
myBirthdayCalendar.add_birthday("Udaya", "1987-10-25")
# myBirthdayCalendar.calculate_age("Udaya") => 37


```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
