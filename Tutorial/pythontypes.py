def add(firstName: str | None, lastName:str =None):
    if(firstName !=None):
        firstName.capitalize()

    return firstName + " " + lastName


fname = None
lname = "gates"


name = add(fname, lname)
print(name)