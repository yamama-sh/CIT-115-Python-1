from NumerologyLifePathDetails import NumerologyLifePathDetails

name_input = input("Please enter your name: ")
date_input = input("Please enter your birth date (mm-dd-yyyy): ")

person = NumerologyLifePathDetails(name_input, date_input)

print("Name:", person.Name)
print("Birthdate:", person.Birthdate)
print("Attitude:", person.Attitude)
print("Birth Day:", person.BirthDay)
print("Life Path Number:", person.LifePath)
print("Life Path Description:", person.LifePathDescription)
print("Personality:", person.Personality)
print("Power Name:", person.PowerName)
print("Soul:", person.Soul)
