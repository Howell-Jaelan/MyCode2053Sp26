# Tuesday, January 27, 2026

#creating a class called student
class Student:
     
    #need to have the following instance variables
    #fname, lname, id, energy_level

    def __init__(self, fname, lname, id, energy_level=10.0):
        self.fname = fname
        self.lname = lname
        self.id = id
        self.energy_level = energy_level
        

    def __str__(self):
        return f"{self.lname}:  {self.id}"

    
    # first parameter in class methods MUST be self

    #greeting said by student
        
    #take_exam - method subtracts one from the student's energy level

    #get_energy_level - method returns current energy level of student