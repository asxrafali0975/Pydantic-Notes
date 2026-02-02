#serialization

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

Ashraf : Student = Student(name = "Ashraf" , age = 19 , address=address_of_ashraf)  #type = pydantic model


#now if i want to convert this into pythons dictinoary  or JSON

python_dictonary_Ashraf = Ashraf.model_dump()  #dictonairy format , converts everyfield to dictoniary 
print(python_dictonary_Ashraf , type(python_dictonary_Ashraf))

'''

python_dictonary_Ashraf = Ashraf.model_dump(include=['name' , 'address']) 
this will only include fields which are present inside include


python_dictonary_Ashraf = Ashraf.model_dump(exclude=['name' , 'address']) 
this will only exclude fields which are present inside and take rest of the fields


'''

python_dictonary_Ashraf = Ashraf.model_dump_json()    #json format
# print(python_dictonary_Ashraf , type(python_dictonary_Ashraf))



    
    
