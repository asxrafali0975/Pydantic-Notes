#nested models
from pydantic import BaseModel
from typing import Any

class Address_Class(BaseModel):
    city : str
    state: str
    pincode : int

class Student(BaseModel):
    name : str
    age : int
    address : Address_Class
    
address_of_ashraf : Any = Address_Class(city = "kanpur" , state ="UP" , pincode = 208010)

Ashraf : Student = Student(name = "Ashraf" , age = 19 , address=address_of_ashraf)
    
    
print(Ashraf)