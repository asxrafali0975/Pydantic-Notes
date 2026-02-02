from pydantic import BaseModel , EmailStr , HttpUrl , Field ,computed_field
from typing import Optional


class Student(BaseModel):
    
    height : int 
    weight: int
    
    
    
    @computed_field
    @property
    def calculate_bmi(self)-> int:
        bmi = self.height//self.weight
        return bmi
    
    
stud1 = Student(height=10 , weight=5)

print(stud1.calculate_bmi)
 
    


    
    
    