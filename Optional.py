from pydantic import BaseModel , EmailStr , HttpUrl , Field
from typing import Optional


class Student(BaseModel):
    name : str  = Field(max_digits= 10 , default = "hey")
    id : int = 0 #default value
    contacts : dict[str,str]
    allergies : Optional[list[str]] = None  #optional value default None
    Linkedin : HttpUrl
    email : EmailStr
    age: int  = Field(gt =18 , lt =  30) #range of interger
    

    
stud1 : Student = Student(name = "ash" ,  contacts={"ph":"7084315224"}  , email ="hello@xyz.com" , Linkedin='https://www.linkedin.com/feed/' , age=29)

print(stud1)

    
    
    